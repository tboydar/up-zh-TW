# 參與貢獻

感謝你願意協助改善《人生進階指南》正體中文（台灣）版。這個倉庫以內容在地化為核心：把上游簡體原文轉成自然、一致的台灣中文，同時保留作者的個人經歷、語氣與文化脈絡。

本衍生版本沿用原作授權，採 [創用 CC 姓名標示─非商業性 4.0 國際（CC BY-NC 4.0）](LICENSE)。送出貢獻即表示你同意以相同授權釋出。

## 開發環境

需要以下工具：

- Python 3.10 以上（僅用標準函式庫，不需安裝 Python 套件）
- [OpenCC](https://github.com/BYVoid/OpenCC) CLI：macOS `brew install opencc`、Ubuntu/Debian `sudo apt-get install opencc`
- Node.js 18 以上（`scripts/check-content.mjs` 零外部相依）

`scripts/zh-TW-convert.py` 直接呼叫 `opencc` 指令。Windows 可攜版若無法用 `-c s2twp` 找到設定檔，請設定環境變數 `OPENCC_CONFIG` 指向 `s2twp.json` 的絕對路徑，例如：

```powershell
$env:PATH = "C:\path\to\opencc;$env:PATH"
$env:OPENCC_CONFIG = "C:\path\to\share\opencc\s2twp.json"
```

其他平台使用預設的 `s2twp` 即可。

## 送出修改前

在倉庫根目錄執行：

```bash
python3 scripts/test_convert.py
python3 scripts/test_check_zh_tw.py
python3 scripts/check_zh_tw.py
node scripts/check-content.mjs
```

通過的輸出會包含：

- `test_convert.py`：轉換 pipeline 的修正案例與誤傷案例全部通過
- `test_check_zh_tw.py`：台灣用語檢查器的單元測試全部通過
- `check_zh_tw.py`：`docs/` 非英文 Markdown 無未處理的用語差異，且例外清單無失效項目
- `check-content.mjs`：本地連結、SUMMARY 一致性與陳舊字串檢查通過

CI 會執行同一組指令，請確認全部通過再請求審查。

## 審校流程

1. **初譯**：轉換器（OpenCC `s2twp` → `scripts/tw-dict.txt` → 一對多字元修正）產生初稿。
2. **校對**：人工檢查語境相依詞與專有名詞。`scripts/tw-review.txt` 列出不宜自動替換的詞；`scripts/zh-TW-convert.py --report` 可產生出現位置報告。專有名詞的保護清單在 `scripts/zh-TW-convert.py` 的 `PROTECTED_TERMS`。
3. **審校**：檢查台灣慣用語、錯字、斷句與專名是否被誤轉。修正時只做語言在地化，不改寫作者敘事，也不把公司名、人名、地名等專名「台灣化」。

轉換規則是共用資產：若發現規則漏轉或誤傷，請在 `scripts/tw-dict.txt` 或對應的修正清單調整，並在 `scripts/test_convert.py` 補上會失敗的案例，而不是只手改單一檔案。只改 `docs/` 的內容修正，請直接修改條目。

## 台灣用語檢查與例外清單

`scripts/check_zh_tw.py` 會對 `docs/**/*.md`（排除 `docs/en/`）逐檔重跑完整轉換流程，與現況不同的行會列成 `檔案:行號` 的差異，並以離開碼表示結果：

- `0`：通過
- `1`：有未處理的用語差異，或例外清單有失效項目
- `2`：例外清單格式錯誤

若差異是應該修正的內容，請直接改原文。若該行是已人工確認要保留的專名、語境用法，或 OpenCC 的已知誤轉（例如「英文檔案」被誤轉為「英文件案」），請登錄在 `scripts/zh-tw-exceptions.json`：

```json
{
  "version": 1,
  "exceptions": [
    {
      "file": "docs/threads/part-1/4-reading.md",
      "sha256": "<原行去頭尾空白後的 UTF-8 SHA-256>",
      "reason": "保留原因（必填，會顯示在檢查報告）",
      "sample": "原行文字片段（選填，方便人工辨識）"
    }
  ]
}
```

- `file` 使用相對於倉庫根目錄的路徑，例如 `docs/README.md`。
- `sha256` 只綁定「檔案 + 原行內容」，不含行號或縮排空白，因此行號位移不會讓例外失效。
- 原行一旦修改或刪除，舊例外會變成 `stale` 並使檢查失敗；若新行仍有差異，也會另外列出。確認後請更新或移除該筆例外。
- `reason` 必須寫明保留依據，不接受空白原因，重複的 `file` + `sha256` 也會被拒絕。

計算某一行雜湊的方式（UTF-8 編碼、去頭尾空白）：

```bash
python3 -c "import hashlib; print(hashlib.sha256('要登錄的原行文字'.strip().encode('utf-8')).hexdigest())"
```

`reason` 應說明為什麼這是正確或必須保留的用法；能附出處或上下文更好。

## 提交 Pull Request

- 一個 PR 聚焦一類變更（內容修正、規則調整、工具改善），並在描述說明動機與驗證結果。
- 若修改轉換規則，請同步更新 `scripts/test_convert.py` 與 `README.md` 的測試數量。
- 若修改檢查器或例外清單格式，請更新 `scripts/test_check_zh_tw.py` 與本文件。
- 若新增例外，請在 PR 描述簡述每筆保留理由。
- 請勿把根目錄 `README.md` 與 `docs/en/` 納入自動轉換；它們由維護者自行維護。

## 回報問題

可透過 GitHub Issues 回報，倉庫提供三種範本：

- **用詞建議**：某個詞在台灣習慣用法不同，建議調整詞典或內容。
- **簡體／中國用語混入**：文件仍有未台灣化的字詞或簡體字。
- **錯字或連結錯誤**：錯字、斷句、壞連結或格式問題。

回報時請附上檔案路徑與原文片段；若是 `check_zh_tw.py` 的輸出，整段貼上即可。
