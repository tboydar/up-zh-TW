#!/usr/bin/env python3
"""台灣用語檢查器（scripts/check_zh_tw.py）的回歸測試。

用法：python3 scripts/test_check_zh_tw.py
需先安裝 OpenCC CLI（macOS 可用 brew install opencc；Ubuntu 可用 apt-get install opencc）。
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import check_zh_tw as checker  # noqa: E402

CLEAN_LINE = "我們透過閱讀學習新知識，並把單字整理成筆記。"
BAD_LINE = "这个软件支持自定义模板和默认设置。"
BAD_LINE_TW = "這個軟體支援自訂範本和預設設定。"
OPENCC_BUG_LINE = "喜歡技術就讀英文檔案和 Issue；"
OPENCC_BUG_LINE_TW = "喜歡技術就讀英文件案和 Issue；"
VALID_SHA = "0" * 64


class CheckZhTwTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.converter = checker.load_converter()
        cls.pairs = cls.converter.load_dict(cls.converter.DICT_FILE)

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.exceptions = self.root / "exceptions.json"
        self.write_exceptions([])

    def write_exceptions(self, entries, **overrides):
        data = {"version": 1, "exceptions": entries}
        data.update(overrides)
        self.exceptions.write_bytes(
            json.dumps(data, ensure_ascii=False).encode("utf-8")
        )

    def write_doc(self, relative, text):
        path = self.docs / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        return path

    def check(self):
        return checker.check_documents(
            self.docs, self.exceptions, converter=self.converter, pairs=self.pairs
        )

    def test_clean_taiwanese_document_passes(self):
        self.write_doc("guide.md", f"# 標題\n\n{CLEAN_LINE}\n")
        result = self.check()
        self.assertTrue(result.ok)
        self.assertEqual(result.files_checked, 1)
        self.assertEqual(result.drifts, [])
        self.assertEqual(result.stale, [])

    def test_reports_simplified_and_china_terms_with_location(self):
        self.write_doc("guide.md", f"# 標題\n\n{BAD_LINE}\n")
        result = self.check()
        self.assertFalse(result.ok)
        self.assertEqual(len(result.drifts), 1)
        drift = result.drifts[0]
        self.assertEqual(drift.path, "docs/guide.md")
        self.assertEqual(drift.line_no, 3)
        self.assertEqual(drift.original, BAD_LINE)
        self.assertEqual(drift.suggested, BAD_LINE_TW)

    def test_reports_through_reading_as_taiwan_usage(self):
        self.write_doc("guide.md", "請通過閱讀學習。\n")
        result = self.check()
        self.assertEqual(len(result.drifts), 1)
        self.assertEqual(result.drifts[0].suggested, "請透過閱讀學習。")

    def test_normalizes_platform_variant_to_taiwan_form(self):
        self.write_doc("guide.md", "我們使用平臺學習。\n")
        result = self.check()
        self.assertEqual(len(result.drifts), 1)
        self.assertEqual(result.drifts[0].suggested, "我們使用平台學習。")

    def test_protected_terms_are_not_misconverted(self):
        self.write_doc("clean.md", "在字節跳動工作。\n")
        self.assertTrue(self.check().ok)

        self.write_doc("clean.md", "在字节跳动工作。\n")
        result = self.check()
        self.assertEqual(len(result.drifts), 1)
        self.assertEqual(result.drifts[0].suggested, "在字節跳動工作。")

    def test_reviewed_exception_suppresses_drift(self):
        line = f"  {OPENCC_BUG_LINE}  "
        self.write_exceptions(
            [
                {
                    "file": "docs/guide.md",
                    "sha256": checker.sha256_line(OPENCC_BUG_LINE),
                    "reason": "OpenCC 誤轉，保留台灣用法「英文檔案」。",
                }
            ]
        )
        self.write_doc("guide.md", f"{line}\n")
        result = self.check()
        self.assertTrue(result.ok)
        self.assertEqual(result.drifts, [])
        self.assertEqual(result.exceptions_used, 1)
        self.assertEqual(result.exceptions_total, 1)
        self.assertEqual(result.stale, [])

    def test_exception_hash_matches_trimmed_crlf_line(self):
        self.write_exceptions(
            [
                {
                    "file": "docs/guide.md",
                    "sha256": checker.sha256_line(f"\t{BAD_LINE} "),
                    "reason": "測試縮排與 CRLF。",
                }
            ]
        )
        self.write_doc("guide.md", f"# 標題\r\n\t{BAD_LINE} \r\n")
        result = self.check()
        self.assertTrue(result.ok)
        self.assertEqual(result.exceptions_used, 1)

    def test_exception_scope_is_limited_to_registered_file(self):
        self.write_exceptions(
            [
                {
                    "file": "docs/other.md",
                    "sha256": checker.sha256_line(BAD_LINE),
                    "reason": "只登錄在另一個檔案。",
                }
            ]
        )
        self.write_doc("guide.md", f"{BAD_LINE}\n")
        result = self.check()
        self.assertFalse(result.ok)
        self.assertEqual(len(result.drifts), 1)
        self.assertEqual(result.exceptions_used, 0)
        self.assertEqual(len(result.stale), 1)

    def test_changed_line_invalidates_old_exception_and_reports_new_drift(self):
        old_line = "請通過閱讀學習。"
        new_line = "請通過閱讀學習新知識。"
        self.write_exceptions(
            [
                {
                    "file": "docs/guide.md",
                    "sha256": checker.sha256_line(old_line),
                    "reason": "舊版已審校。",
                }
            ]
        )
        self.write_doc("guide.md", f"{new_line}\n")
        result = self.check()
        self.assertFalse(result.ok)
        self.assertEqual(len(result.stale), 1)
        self.assertEqual(result.stale[0]["sha256"], checker.sha256_line(old_line))
        self.assertEqual(len(result.drifts), 1)
        self.assertEqual(result.drifts[0].original, new_line)
        self.assertEqual(result.drifts[0].suggested, "請透過閱讀學習新知識。")

    def test_exception_is_stale_when_line_is_already_clean(self):
        self.write_exceptions(
            [
                {
                    "file": "docs/guide.md",
                    "sha256": checker.sha256_line(CLEAN_LINE),
                    "reason": "現在已無差異。",
                }
            ]
        )
        self.write_doc("guide.md", f"{CLEAN_LINE}\n")
        result = self.check()
        self.assertFalse(result.ok)
        self.assertEqual(result.drifts, [])
        self.assertEqual(result.exceptions_used, 0)
        self.assertEqual(len(result.stale), 1)

    def test_english_directory_is_excluded(self):
        self.write_doc("en/guide.md", f"{BAD_LINE}\n")
        self.write_doc("zh/guide.md", f"{CLEAN_LINE}\n")
        result = self.check()
        self.assertTrue(result.ok)
        self.assertEqual(result.files_checked, 1)

    def test_missing_docs_directory_is_an_error(self):
        empty = self.root / "missing"
        result = checker.check_documents(
            empty, self.exceptions, converter=self.converter, pairs=self.pairs
        )
        self.assertFalse(result.ok)
        self.assertEqual(len(result.errors), 1)
        self.assertIn("文件目錄不存在", result.errors[0])

    def test_missing_exceptions_file_raises(self):
        with self.assertRaises(checker.ExceptionsFileError):
            checker.load_exceptions(self.root / "nope.json")

    def test_invalid_exceptions_files_are_rejected(self):
        valid_entry = {
            "file": "docs/guide.md",
            "sha256": VALID_SHA,
            "reason": "測試。",
        }
        bad_payloads = {
            "not object": [],
            "wrong version": {"version": 2, "exceptions": []},
            "missing list": {"version": 1},
            "entry not object": {"version": 1, "exceptions": ["x"]},
            "empty file": {"version": 1, "exceptions": [{**valid_entry, "file": ""}]},
            "uppercase sha": {
                "version": 1,
                "exceptions": [{**valid_entry, "sha256": "A" * 64}],
            },
            "short sha": {
                "version": 1,
                "exceptions": [{**valid_entry, "sha256": "abc"}],
            },
            "empty reason": {
                "version": 1,
                "exceptions": [{**valid_entry, "reason": "  "}],
            },
            "duplicate entry": {"version": 1, "exceptions": [valid_entry, valid_entry]},
        }
        for label, payload in bad_payloads.items():
            with self.subTest(label=label):
                self.exceptions.write_bytes(
                    json.dumps(payload, ensure_ascii=False).encode("utf-8")
                )
                with self.assertRaises(checker.ExceptionsFileError):
                    checker.load_exceptions(self.exceptions)

    def test_cli_exit_codes_and_report(self):
        self.write_doc("guide.md", f"{BAD_LINE}\n")
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = checker.main(
                ["--docs", str(self.docs), "--exceptions", str(self.exceptions)]
            )
        self.assertEqual(code, 1)
        self.assertIn("docs/guide.md:1", stdout.getvalue())
        self.assertIn(BAD_LINE_TW, stdout.getvalue())

        self.write_doc("guide.md", f"{CLEAN_LINE}\n")
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            code = checker.main(
                ["--docs", str(self.docs), "--exceptions", str(self.exceptions)]
            )
        self.assertEqual(code, 0)
        self.assertIn("台灣用語檢查通過", stdout.getvalue())

        self.exceptions.write_bytes(b"{not json")
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = checker.main(
                ["--docs", str(self.docs), "--exceptions", str(self.exceptions)]
            )
        self.assertEqual(code, 2)
        self.assertIn("例外清單錯誤", stderr.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
