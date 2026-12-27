#!/usr/bin/env python3
"""
正體中文（台灣）轉換 pipeline — byoungd/up → tboydar/up-zh-TW

四階段：
  1. 專有名詞保護        公司名/人名換成哨符，避免 s2twp 誤轉（字節→位元組）
  2. OpenCC s2twp        字元 + 基本台灣用語（最重的一層）
  3. tw-dict.txt          自訂無歧義用語，fixpoint 迭代（處理規則連鎖）
  4. 一對多 regex 修正    OpenCC 選錯的字（只/隻、制/製、週/周、後/后…）

另有 tw-review.txt：語境相依、有風險的詞（大數據/數據/訪問），
本程式「只報告出現位置、不自動替換」，交由人工判斷。

轉換範圍：docs/ 底下的 .md，排除 docs/en/（英文版）。
根目錄的 README.md 刻意不納入 —— 它是本專案自行維護的說明文件，
其中含有轉換規則的描述文字（例如「臺/台」「後/后」），若一併轉換會
把規則說明本身改成自我矛盾的內容（臺/台 → 台/台）。

用法：
  python3 scripts/zh-TW-convert.py            # 轉換 docs/（排除 docs/en/），in-place
  python3 scripts/zh-TW-convert.py --dry-run   # 只報告，不改檔
  python3 scripts/zh-TW-convert.py --report    # 只印語境相依詞的審校報告
  python3 scripts/test_convert.py              # 回歸測試

需先安裝 OpenCC CLI（macOS: brew install opencc；Ubuntu: sudo apt-get install opencc）。
Windows 可攜版可用環境變數 OPENCC_CONFIG 指向 s2twp.json 的絕對路徑。
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SKIP = DOCS / "en"
SCRIPTS = ROOT / "scripts"
DICT_FILE = SCRIPTS / "tw-dict.txt"
REVIEW_FILE = SCRIPTS / "tw-review.txt"

# ============ 專有名詞保護 ============
# s2twp 會把公司名/人名硬套 IT 詞庫（字節跳動→位元組跳動、天后→天後）。
# 作法：轉換前把這些詞換成不會被 OpenCC 動到的哨符，轉換後再還原。
PROTECTED_TERMS: list[str] = [
    "字节跳动", "字节", "网易", "高德", "周杰伦", "周国平",
    "字節跳動", "字節",  # 已是繁體的情況
    "文本",  # 舊版 OpenCC s2twp 會把「文本」轉成「文字」；台灣慣用「文本」
]

_SENTINEL = "@@ZHTW"  # ASCII 哨符，正常內容不會出現此序列


# 「天后」歧義：前面接數字是時間（三天后→三天後），否則是歌后（天后王菲）
_DIVA_RE = re.compile(r"(?<![0-9０-９一二兩三四五六七八九十幾數])天后")


def protect_terms(text: str) -> tuple[str, list[str]]:
    """把專有名詞替換為哨符，回傳 (處理後文字, 還原表)。"""
    saved: list[str] = []
    # 先處理歧義詞「天后」（僅非時間語境才保護）
    def _save_diva(m):
        saved.append("天后")
        return f"{_SENTINEL}{len(saved)-1}{_SENTINEL}"
    text = _DIVA_RE.sub(_save_diva, text)
    for term in PROTECTED_TERMS:
        while term in text:
            text = text.replace(term, f"{_SENTINEL}{len(saved)}{_SENTINEL}", 1)
            saved.append(term)
    return text, saved


def restore_terms(text: str, saved: list[str]) -> str:
    """把哨符還原為專有名詞（還原為台灣慣用字形）。"""
    fixups = {"字节跳动": "字節跳動", "字节": "字節", "网易": "網易", "高德": "高德",
              "周杰伦": "周杰倫", "周国平": "周國平"}
    for i, term in enumerate(saved):
        text = text.replace(f"{_SENTINEL}{i}{_SENTINEL}", fixups.get(term, term))
    return text


# ============ 一對多字元修正 ============
# OpenCC s2twp 在簡→繁「一對多」映射上會選錯字，以下針對確定安全的組合修正。
# 每條都限縮在明確的詞彙脈絡中，避免誤傷正確用法（例：「一隻貓」的隻不會被動到）。
ONE_TO_MANY_FIXES: list[tuple[str, str]] = [
    # 只/隻：隻作量詞時後接名詞（一隻貓），接下列動詞/副詞必為「只」
    # 前面若是數量詞（兩隻好…、一隻要…）則為量詞，不可替換 → 用負向後查排除
    (r"(?<![一二兩三四五六七八九十幾數幾0-9０-９])隻"
     r"(用|能|是|有|會|好|想|看|聽|做|靠|需|要|把|讓|為|剩|差|怕|管"
     r"|背|查|問|在|停|剩|談|講|說|寫|讀|記|求|顧|知|見|求|認|憑|由|等|限|收|花)", r"只\1"),
    # 制/製：規章、制度、政策用「制定」；製造實體物才用「製」
    (r"製定", "制定"),
    (r"製度", "制度"),
    (r"控製", "控制"),
    (r"體製", "體制"),
    (r"機製", "機制"),
    # 週/周：時間單位用「週」（數字+周、幾周、周後/內）
    (r"([0-9０-９幾數兩三四五六七八九十])(\s*)周(?![長邊圍遭易])", r"\1\2週"),
    (r"周(?=[內末])", "週"),
    (r"(按|這|那|每|上|下|本|整|全|餘|多|半|近|前|後)周(?![長邊圍遭易恩])", r"\1週"),
    (r"周(?=期性?複習|復習)", "週"),
    # 後/后：時間 after 用「後」（皇后、后冠才用后）
    (r"([0-9０-９幾兩三四五六七八九十百千]+\s*(?:天|年|月|日|週|周|小時|分鐘|秒))后", r"\1後"),
    (r"(以|之|然|最|日|事|稍|隨|落|背|身|往|向|過|其|此|前|先)后", r"\1後"),
    # 反引號/括號包住數字的情況（例：`2-3` 天后）
    (r"(天|年|月|日|週|小時|分鐘|秒)后", r"\1後"),
    # 乾/幹/干：擠乾=dry、干擾=interfere
    (r"擠幹", "擠乾"),
    (r"曬幹", "曬乾"),
    (r"烘幹", "烘乾"),
    (r"幹擾", "干擾"),
    (r"幹涉", "干涉"),
    (r"若幹", "若干"),
    # 裡/里：方位詞用「裡」（里限距離、地名、鄰里）
    (r"(縫隙|房間|屋子|心|夜|這|那|哪|骨子|家|城|眼|嘴|手|包|袋|抽屜|腦|懷"
     r"|彎路|路|本|指南|群|世界|生活|夢|書|文|課|店|校|園|窩|角落|口袋|櫃子"
     r"|Project|project|專案|資料夾|檔案|列表|清單)里(?![程數])", r"\1裡"),
    (r"里(?=面|頭)", "裡"),
    # 麵/面：麵=noodle，其餘為「面」
    (r"麵(向|對|臨|試|積|板|貌|容|子|前|後|世|談|額|色|孔)", r"面\1"),
    (r"(方|表|正|反|側|全|片|局|介|畫|封|桌|地|水|海|路|頁|版|界|層)麵", r"\1面"),
    # 准/準：準備、標準用「準」；批准、准許用「准」
    (r"准(備|確|時|則|星|繩|信|許可證)", r"準\1"),
    (r"(標|基|水|精|校|對|瞄|看)准", r"\1準"),
    # 複/復：複習、複雜用「複」；恢復、復原用「復」
    (r"復(用|製|印本|數|選|審|核對)", r"複\1"),
    (r"復習", "複習"),
    (r"復雜", "複雜"),
    (r"復印", "影印"),
    (r"重復", "重複"),
    # 髮/發：頭髮用髮，其餘動詞用發
    (r"髮(了|瘋|現|生|表|展|明|送|布|射|揮|動|起|作|燒|言|問|覺)", r"發\1"),
    (r"(總|董事長|經理|老)髮", r"\1發"),
    # 媽/嗎：語氣詞在句末用嗎，「媽的」是名詞
    (r"嗎的", "媽的"),
    # 通過/透過：較舊版 OpenCC s2twp 會把「通過考試」一類 pass 義也轉成「透過」，
    # 新版已修正；這裡明列需保留「通過」的搭配，讓各版本輸出一致。
    (r"透過(考試|測驗|檢定|認證|體檢|安檢|筆試|口試|面試)", r"通過\1"),
    # 臺/台：台灣現行日常書寫統一用「台」（台灣、平台、舞台、電台、後台）
    # 「臺」僅保留於古典/正式專名（本語料無此需求）
    (r"臺", "台"),
    # 檯/台：量詞「一台電腦」用台；檯限檯面/吧檯/櫃檯
    (r"([一二三四五六七八九十兩幾0-9０-９])\s*檯(?=筆記|電腦|機器|車|伺服器|主機|相機|冰箱|電視)", r"\1台"),
    (r"檯(筆記型電腦|電腦|機器|伺服器|主機)", r"台\1"),
]

_COMPILED_FIXES = [(re.compile(p), r) for p, r in ONE_TO_MANY_FIXES]


def load_dict(path: Path) -> list[tuple[str, str]]:
    """讀詞典，回傳 (來源, 目標) 配對，依來源長度遞減排序（避免短詞吃掉長詞）。"""
    pairs: list[tuple[str, str]] = []
    if not path.exists():
        return pairs
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].rstrip()  # 去註解
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        src, dst = parts[0].strip(), parts[1].strip()
        if src and dst and src != dst:
            pairs.append((src, dst))
    pairs.sort(key=lambda p: len(p[0]), reverse=True)  # 長詞優先
    return pairs


def opencc_s2twp(text: str) -> str:
    """透過 opencc CLI 做 s2twp 轉換。

    OPENCC_CONFIG 可指定設定檔路徑（例如 Windows 可攜版）；預設使用 s2twp。
    """
    config = os.environ.get("OPENCC_CONFIG", "s2twp")
    try:
        proc = subprocess.run(
            ["opencc", "-c", config],
            input=text, text=True, encoding="utf-8", capture_output=True, check=True,
        )
    except FileNotFoundError as exc:
        raise SystemExit(
            "找不到 opencc CLI；請先安裝 OpenCC（macOS: brew install opencc、"
            "Ubuntu: sudo apt-get install opencc）。"
        ) from exc
    return proc.stdout


def apply_dict(text: str, pairs: list[tuple[str, str]], max_passes: int = 5) -> str:
    """反覆套用詞典直到不再變動（fixpoint）。

    單次線性套用會漏掉「連鎖規則」：例如詞典同時有 `英語→英文` 與
    `地道英文→道地英文`，長詞優先排序會讓後者先跑，但此時文中還是
    「地道英語」而配不上；等前者跑完才出現「地道英文」，規則卻已跑過。
    迭代至 fixpoint 可解，max_passes 為防呆上限（避免規則互相循環）。
    若目標詞本身含有來源詞（如 算力→運算力），以負向後查避免把已轉換的
    「運算力」再展開成「運運算力」。
    """
    for _ in range(max_passes):
        before = text
        for src, dst in pairs:
            if src in dst and dst.count(src) == 1:
                prefix, suffix = dst.split(src)
                pattern = (
                    (rf"(?<!{re.escape(prefix)})" if prefix else "")
                    + re.escape(src)
                    + (rf"(?!{re.escape(suffix)})" if suffix else "")
                )
                text = re.sub(pattern, lambda _m, d=dst: d, text)
            else:
                text = text.replace(src, dst)
        if text == before:
            break
    return text


def fix_one_to_many(text: str) -> str:
    """修正 OpenCC 一對多映射選錯的字（只/隻、制/製、週/周、後/后…）。"""
    for pattern, repl in _COMPILED_FIXES:
        text = pattern.sub(repl, text)
    return text


def convert_text(text: str, pairs: list[tuple[str, str]]) -> str:
    """完整轉換流程：保護專有名詞 → s2twp → 詞典 → 一對多修正 → 還原。"""
    text, saved = protect_terms(text)
    text = opencc_s2twp(text)
    text = apply_dict(text, pairs)
    text = fix_one_to_many(text)
    text = restore_terms(text, saved)
    return text


def iter_md_files():
    for p in sorted(DOCS.rglob("*.md")):
        if SKIP in p.parents or p.relative_to(DOCS).parts[0:1] == ("en",):
            continue
        yield p


def cmd_convert(args):
    pairs = load_dict(DICT_FILE)
    n = 0
    for md in iter_md_files():
        original = md.read_text(encoding="utf-8")
        converted = convert_text(original, pairs)
        if args.dry_run:
            changed = original != converted
            print(f"[{'改' if changed else '同'}] {md.relative_to(ROOT)}")
        else:
            md.write_text(converted, encoding="utf-8")
            print(f"[✓] {md.relative_to(ROOT)}")
        n += 1
    mode = "（dry-run，未寫入）" if args.dry_run else ""
    print(f"\n完成 {n} 個檔案{mode}。")


def cmd_report(args):
    """印出語境相依詞的出現位置，供人工/subagent 審校。"""
    review_terms = [t for t in load_dict(REVIEW_FILE)]
    # review 詞典只有一欄時也容許（來源詞列表）
    terms = [p[0] for p in review_terms] or [
        "質量", "數據", "訪問", "鏈接", "點擊", "默認", "質量",
    ]
    print(f"=== 語境相依詞審校報告（共 {len(terms)} 個詞，需人工判斷是否替換）===\n")
    pattern = re.compile("|".join(map(re.escape, terms)))
    total = 0
    for md in iter_md_files():
        rel = md.relative_to(ROOT)
        text = md.read_text(encoding="utf-8")
        hits = {}
        for i, line in enumerate(text.splitlines(), 1):
            for m in pattern.findall(line):
                hits.setdefault(m, []).append(i)
        if hits:
            total += sum(len(v) for v in hits.values())
            print(f"## {rel}")
            for term, lines in sorted(hits.items()):
                sample = next((l for l in text.splitlines() if term in l), "").strip()[:70]
                print(f"  {term} ×{len(lines):>2}  行:{lines[:8]}{'…' if len(lines) > 8 else ''}")
                print(f"      例：{sample}")
            print()
    print(f"共 {total} 處需審校。")


def main():
    ap = argparse.ArgumentParser(description="正體中文（台灣）轉換 pipeline")
    grp = ap.add_mutually_exclusive_group()
    grp.add_argument("--dry-run", action="store_true", help="只報告，不改檔")
    grp.add_argument("--report", action="store_true", help="只印語境相依詞審校報告")
    args = ap.parse_args()
    if args.report:
        cmd_report(args)
    else:
        cmd_convert(args)


if __name__ == "__main__":
    main()
