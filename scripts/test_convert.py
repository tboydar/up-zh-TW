#!/usr/bin/env python3
"""轉換 pipeline 的回歸測試。

用法：python3 scripts/test_convert.py
需先安裝 OpenCC（macOS 可用 brew install opencc）

測試分兩類：
  1. 修正案例 — 確認已知錯誤被修好
  2. 誤傷案例 — 確認正確用法沒被改壞（同等重要，過度替換比漏替換更難發現）
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def load_converter():
    spec = importlib.util.spec_from_file_location("conv", SCRIPTS / "zh-TW-convert.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# (簡體輸入, 期望正體台灣輸出, 說明)
FIX_CASES: list[tuple[str, str, str]] = [
    # 專有名詞保護
    ("在字节做容器安全", "在字節做容器安全", "ByteDance 不可轉為位元組"),
    ("原本他留在字节", "原本他留在字節", "ByteDance 2"),
    # 只/隻
    ("而不是只背单词", "而不是只背單字", "只背"),
    ("而不是只查定义", "而不是只查定義", "只查"),
    ("别只问答案", "別只問答案", "只問"),
    ("不是只在顺风时", "不是只在順風時", "只在"),
    ("而不是只停在", "而不是只停在", "只停"),
    # 週/周
    ("按周执行", "按週執行", "按週"),
    ("我这周要学会", "我這週要學會", "這週"),
    ("长达80余周", "長達80餘週", "餘週"),
    ("投入几周时间", "投入幾週時間", "幾週"),
    ("在 8 周内学习", "在 8 週內學習", "數字+週"),
    # 裡/里
    ("从弯路里借光", "從彎路裡借光", "彎路裡"),
    ("放到生词本里", "放到生詞本裡", "本裡"),
    ("在一个 Project 里", "在一個 Project 裡", "Project 裡"),
    # 準/准、複/復
    ("如果你只准备", "如果你只準備", "只準備"),
    ("拿来复用的句型", "拿來複用的句型", "複用"),
    ("进行复习", "進行複習", "複習"),
    # 台灣用語
    ("了解地道英语", "瞭解道地英文", "道地英文（詞典連鎖替換）"),
    ("通过阅读原版书", "透過閱讀原版書", "透過"),
    ("英语水平等级", "英文程度等級", "程度"),
    ("我的简历", "我的履歷", "履歷"),
    ("初中同学", "國中同學", "國中"),
    ("班主任", "班導師", "班導師"),
    # s2twp 語境誤轉
    ("遗忘进程是不均衡的", "遺忘歷程是不均衡的", "遺忘歷程"),
    # 其他一對多
    ("亲手制定的手册", "親手制定的手冊", "制定"),
    ("把水挤干了", "把水擠乾了", "擠乾"),
    ("干扰学习", "干擾學習", "干擾"),
    ("龚总发了疯", "龔總發了瘋", "發瘋"),
]

# (簡體輸入, 期望輸出, 說明) — 這些「正確用法」不可被改壞
NO_HARM_CASES: list[tuple[str, str, str]] = [
    ("两只好可爱的猫", "兩隻好可愛的貓", "量詞隻（隻好）"),
    ("一只要吃饭的猫", "一隻要吃飯的貓", "量詞隻（隻要）"),
    ("这只狗", "這隻狗", "量詞隻（這隻）"),
    ("这只不过是小插曲", "這只不過是小插曲", "只不過＝only，非量詞"),
    ("天后王菲", "天后王菲", "天后＝歌后，非時間"),
    ("三天后见", "三天後見", "三天後＝時間"),
    ("圆的周长", "圓的周長", "周長"),
    ("周围环境", "周圍環境", "周圍"),
    ("周杰伦", "周杰倫", "人名周"),
    ("公里数", "公里數", "公里"),
    ("里程碑", "里程碑", "里程碑"),
    ("阿里巴巴", "阿里巴巴", "阿里"),
    ("批准", "批准", "批准（非準備）"),
    ("恢复健康", "恢復健康", "恢復"),
    ("报复心态", "報復心態", "報復"),
    ("制造业", "製造業", "製造"),
    ("一碗牛肉面", "一碗牛肉麵", "牛肉麵"),
    ("头发很长", "頭髮很長", "頭髮"),
    ("皇后与国王", "皇后與國王", "皇后"),
    ("台灯", "檯燈", "檯燈"),
    ("平台", "平台", "平台（統一用台）"),
    ("通过考试", "通過考試", "通過考試（非透過）"),
    ("通过认证", "通過認證", "通過認證（非透過）"),
    ("大数据", "大數據", "大數據（舊版 OpenCC 不轉成大資料）"),
    ("算法", "演算法", "演算法（舊版 OpenCC 不重複成演演算法）"),
    ("乌托邦", "烏托邦", "烏托邦（舊版 OpenCC 不轉成烏託邦）"),
    ("運算力很強", "運算力很強", "既有運算力不可再擴張"),
    ("生成文本", "生成文本", "文本保留（舊版 OpenCC 不轉成文字）"),
]


def main() -> int:
    conv = load_converter()
    pairs = conv.load_dict(conv.DICT_FILE)

    failures: list[str] = []
    total = 0

    for label, cases in (("修正", FIX_CASES), ("誤傷", NO_HARM_CASES)):
        print(f"\n=== {label}案例 ({len(cases)}) ===")
        for src, expected, desc in cases:
            total += 1
            got = conv.convert_text(src, pairs)
            if got == expected:
                print(f"  ✓ {desc}")
            else:
                print(f"  ✗ {desc}: [{src}] 期望[{expected}] 得到[{got}]")
                failures.append(f"{desc}: 期望[{expected}] 得到[{got}]")

    print(f"\n{'=' * 40}")
    if failures:
        print(f"失敗 {len(failures)}/{total}")
        return 1
    print(f"✅ 全部通過 {total}/{total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
