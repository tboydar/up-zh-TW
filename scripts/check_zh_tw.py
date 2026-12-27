#!/usr/bin/env python3
"""台灣用語檢查：找出 docs/ 中尚未台灣化或混入簡體／中國用語的行。

作法是拿現有轉換 pipeline（OpenCC s2twp → 自訂詞典 → 一對多修正）重跑一次，
原文與建議輸出不同就列出 `檔案:行號`。原本就正確的台灣用語（或已人工確認
保留的專名、語境用法）不應被改動，因此以「原行（去頭尾空白）的 SHA-256」
登錄在 scripts/zh-tw-exceptions.json，並附上保留原因。

例外清單綁定「檔案 + 原行雜湊」：原行一旦修改，舊例外即失效（stale）並回報，
避免例外默默掩蓋新內容。

用法：
  python3 scripts/check_zh_tw.py
  python3 scripts/check_zh_tw.py --docs docs --exceptions scripts/zh-tw-exceptions.json
  python3 scripts/test_check_zh_tw.py

需先安裝 OpenCC CLI（macOS: brew install opencc；Ubuntu: sudo apt-get install opencc）。
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
DEFAULT_DOCS = ROOT / "docs"
DEFAULT_EXCEPTIONS = SCRIPTS / "zh-tw-exceptions.json"
CONVERTER_PATH = SCRIPTS / "zh-TW-convert.py"
EXCEPTION_SCHEMA_VERSION = 1
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class ExceptionsFileError(ValueError):
    """例外清單格式或內容錯誤。"""


@dataclass
class Drift:
    path: str
    line_no: int
    original: str
    suggested: str


@dataclass
class CheckResult:
    files_checked: int = 0
    drifts: list[Drift] = field(default_factory=list)
    stale: list[dict[str, Any]] = field(default_factory=list)
    exceptions_used: int = 0
    exceptions_total: int = 0
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.drifts and not self.stale and not self.errors


def load_converter():
    spec = importlib.util.spec_from_file_location("zh_tw_convert", CONVERTER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"無法載入轉換器：{CONVERTER_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha256_line(line: str) -> str:
    """原行去頭尾空白後的 SHA-256（UTF-8）。"""
    return hashlib.sha256(line.strip().encode("utf-8")).hexdigest()


def normalize_exception_file(value: str) -> str:
    value = value.strip().replace("\\", "/")
    while value.startswith("./"):
        value = value[2:]
    return value


def load_exceptions(path: Path) -> list[dict[str, Any]]:
    """讀取並驗證例外清單，回傳正規化後的項目清單。"""
    try:
        raw = path.read_bytes().decode("utf-8-sig")
    except FileNotFoundError as exc:
        raise ExceptionsFileError(f"找不到例外清單：{path}") from exc
    except OSError as exc:
        raise ExceptionsFileError(f"無法讀取例外清單 {path}：{exc}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ExceptionsFileError(f"例外清單不是合法 JSON：{exc}") from exc
    if not isinstance(data, dict):
        raise ExceptionsFileError("例外清單最外層必須是 JSON 物件")
    version = data.get("version")
    if version != EXCEPTION_SCHEMA_VERSION:
        raise ExceptionsFileError(
            f"不支援的例外清單 version：{version!r}（預期 {EXCEPTION_SCHEMA_VERSION}）"
        )
    entries = data.get("exceptions")
    if not isinstance(entries, list):
        raise ExceptionsFileError("例外清單缺少 exceptions 陣列")

    result: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for idx, entry in enumerate(entries):
        where = f"exceptions[{idx}]"
        if not isinstance(entry, dict):
            raise ExceptionsFileError(f"{where} 必須是物件")
        file_value = entry.get("file")
        sha = entry.get("sha256")
        reason = entry.get("reason")
        if not isinstance(file_value, str) or not file_value.strip():
            raise ExceptionsFileError(f"{where}.file 必須是非空字串")
        if not isinstance(sha, str) or not _SHA256_RE.match(sha):
            raise ExceptionsFileError(f"{where}.sha256 必須是 64 位小寫十六進位")
        if not isinstance(reason, str) or not reason.strip():
            raise ExceptionsFileError(f"{where}.reason 必須是非空字串")
        normalized_file = normalize_exception_file(file_value)
        key = (normalized_file, sha)
        if key in seen:
            raise ExceptionsFileError(f"{where} 重複登錄：{normalized_file} / {sha}")
        seen.add(key)
        result.append(
            {
                "file": normalized_file,
                "sha256": sha,
                "reason": reason.strip(),
                "sample": str(entry.get("sample") or "").strip(),
            }
        )
    return result


def iter_markdown(docs_dir: Path):
    """列出 docs/**/*.md，排除 docs/en/（與轉換器範圍一致）。"""
    en_dir = docs_dir / "en"
    for path in sorted(docs_dir.rglob("*.md")):
        if en_dir in path.parents:
            continue
        yield path


def display_path(md: Path, docs_dir: Path) -> str:
    """相對於 docs 上一層的路徑，例如 docs/threads/part-1/7-ai.md。"""
    try:
        return md.relative_to(docs_dir.parent).as_posix()
    except ValueError:
        return md.as_posix()


def check_documents(
    docs_dir: Path,
    exceptions_path: Path,
    converter=None,
    pairs: list[tuple[str, str]] | None = None,
) -> CheckResult:
    """掃描 docs_dir 下所有非英文 Markdown，回傳檢查結果。"""
    if converter is None:
        converter = load_converter()
    if pairs is None:
        pairs = converter.load_dict(converter.DICT_FILE)

    entries = load_exceptions(exceptions_path)
    exception_map = {(e["file"], e["sha256"]): e for e in entries}

    result = CheckResult(exceptions_total=len(entries))
    used: set[tuple[str, str]] = set()
    if not docs_dir.is_dir():
        result.errors.append(f"文件目錄不存在：{docs_dir}")
        result.stale = entries
        return result

    for md in iter_markdown(docs_dir):
        result.files_checked += 1
        rel = display_path(md, docs_dir)
        try:
            original = md.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            result.errors.append(f"{rel} 不是合法 UTF-8：{exc}")
            continue
        original = original.replace("\r\n", "\n").replace("\r", "\n")
        converted = converter.convert_text(original, pairs)
        original_lines = original.splitlines()
        converted_lines = converted.splitlines()
        if len(original_lines) != len(converted_lines):
            result.errors.append(
                f"{rel} 轉換後行數不同（{len(original_lines)} → {len(converted_lines)}），"
                "無法逐行比對"
            )
            continue
        for line_no, (old_line, new_line) in enumerate(
            zip(original_lines, converted_lines), 1
        ):
            if old_line == new_line:
                continue
            key = (rel, sha256_line(old_line))
            if key in exception_map:
                used.add(key)
                continue
            result.drifts.append(
                Drift(rel, line_no, old_line.strip(), new_line.strip())
            )

    result.exceptions_used = len(used)
    result.stale = [
        entry for entry in entries if (entry["file"], entry["sha256"]) not in used
    ]
    return result


def _clip(text: str, width: int = 160) -> str:
    return text if len(text) <= width else text[: width - 1] + "…"


def format_report(result: CheckResult) -> str:
    lines: list[str] = []
    for err in result.errors:
        lines.append(f"✗ {err}")
    if result.drifts:
        lines.append(
            f"✗ 發現 {len(result.drifts)} 行與台灣用語規範不一致"
            "（依 OpenCC s2twp＋自訂詞典建議）："
        )
        for d in result.drifts:
            lines.append(f"  {d.path}:{d.line_no}")
            lines.append(f"    原文：{_clip(d.original)}")
            lines.append(f"    建議：{_clip(d.suggested)}")
        lines.append("  可直接修改原文；若為應保留的專名或語境用法，請登錄例外清單並寫明原因。")
    if result.stale:
        lines.append(
            f"✗ 例外清單有 {len(result.stale)} 筆已失效"
            "（原行已修改或刪除，或轉換結果已無差異）："
        )
        for e in result.stale:
            lines.append(
                f"  {e['file']}  sha256={e['sha256'][:12]}…  原因：{e['reason']}"
            )
        lines.append(
            "  請確認後更新 scripts/zh-tw-exceptions.json，移除或重新登錄例外。"
        )
    if result.ok:
        lines.append(
            f"✓ 台灣用語檢查通過：掃描 {result.files_checked} 個 Markdown 檔案，"
            f"套用 {result.exceptions_used} 筆已審校例外。"
        )
    else:
        lines.append(
            f"掃描 {result.files_checked} 個檔案；例外使用 {result.exceptions_used}/"
            f"{result.exceptions_total} 筆。"
        )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="檢查 docs/ 中的台灣用語與字形（OpenCC s2twp＋自訂詞典）"
    )
    ap.add_argument(
        "--docs",
        type=Path,
        default=DEFAULT_DOCS,
        help="要掃描的文件目錄（預設：docs）",
    )
    ap.add_argument(
        "--exceptions",
        type=Path,
        default=DEFAULT_EXCEPTIONS,
        help="例外清單 JSON（預設：scripts/zh-tw-exceptions.json）",
    )
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = check_documents(args.docs.resolve(), args.exceptions.resolve())
    except ExceptionsFileError as exc:
        print(f"✗ 例外清單錯誤：{exc}", file=sys.stderr)
        return 2
    print(format_report(result))
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
