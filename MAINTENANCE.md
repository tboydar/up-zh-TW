# 內容維護清單

這份清單用於維護《人生進階指南》的內容結構和釋出品質。

## 導航同步

- 根目錄 `SUMMARY.md` 用於倉庫首頁視角，連結應以 `docs/` 開頭。
- `docs/SUMMARY.md` 用於中文 Docsify 站點，連結應相對 `docs/`。
- `docs/en/SUMMARY.md` 用於英文 Docsify 站點，英文缺失的中文章節可使用 `#/threads/...` 指向中文主站。
- 新增公開章節時，同步檢查首頁入口、對應 SUMMARY 和上下篇連結。

## 連結與路徑

- 本地 Markdown 連結應優先使用相對路徑或 Docsify hash 路徑。
- 專案自身 GitHub 倉庫連結使用 `https://github.com/byoungd/up`。
- GitHub Pages 連結使用 `https://byoungd.github.io/up/#/`。
- 保留明確指向外部專案或歷史資料的連結，例如知乎、GitBook、其他倉庫和歷史 issue。

## 內容更新

- AI 工具、模型能力、政策、價格、考試規則等易變資訊必須標註資料日期。
- 涉及 AI 產品能力時，優先引用官方幫助頁、產品部落格或一手資料。
- 歷史敘事和個人復盤不做無必要重寫，只修明顯錯字、斷鏈和結構問題。
- 章節標題層級保持連續：單個頁面以 `#` 開始，主要小節用 `##`。

## 雙語同步

- 中文是主線版本，英文保留核心入口和重點章節。
- 英文頁面若不是完整翻譯，應在開頭標註中文來源或主入口。
- 更新英文學習、AI 學習、首頁路徑時，同步檢查中英文 README 和 SUMMARY。

## 釋出前檢查

```bash
git status -sb
git diff --check
python3 scripts/test_convert.py
python3 scripts/test_check_zh_tw.py
python3 scripts/check_zh_tw.py
node scripts/check-content.mjs
```

上述指令與 `.github/workflows/ci.yml` 相同，push 與 pull request 都會在 Ubuntu 上以 OpenCC CLI 執行。本機需先安裝 OpenCC（`brew install opencc` 或 `apt-get install opencc`）；Windows 可攜版請以 `OPENCC_CONFIG` 指向 `s2twp.json` 的絕對路徑。

`node scripts/check-content.mjs` 是只讀檢查，會掃描本地 Markdown 連結與圖片路徑是否存在（含 URL 編碼路徑的 `decodeURI`）、驗證中文兩份 SUMMARY 一致性，並復刻上述陳舊字串掃描。

`python3 scripts/check_zh_tw.py` 以同一套轉換流程重掃 `docs/**/*.md`（排除 `docs/en/`），列出與台灣用語規範不一致的行。已人工審校保留的專名、語境用法或 OpenCC 已知誤轉，登錄在 `scripts/zh-tw-exceptions.json`（綁定檔案與原行 SHA-256，附保留原因）；原行修改後例外會失效並回報。格式與貢獻方式見 `CONTRIBUTING.md`。
