> 🇹🇼 **正體中文（台灣）版**
> 本倉庫是 [byoungd/up](https://github.com/byoungd/up)《人生進階指南》的正體中文台灣在地化版本。
> 內容以 [OpenCC](https://github.com/BYVoid/OpenCC) `s2twp` 搭配自訂台灣用語詞典與一對多字元修正轉換，並經多輪人工審校。
> 原作者 [byoungd](https://github.com/byoungd) 保留一切權利；本衍生版本同樣採 [創用 CC 姓名標示─非商業性 4.0 國際](https://creativecommons.org/licenses/by-nc/4.0/deed.zh_TW) 授權。

[`正體中文`](docs/README.md) | [`English`](docs/en/README.md)

# 人生進階指南

一份從英文學習出發，寫給普通人持續成長、重新掌握人生主動權的開放指南。

它仍保留了[離譜的英文學習指南/英文學習教程](https://github.com/byoungd/up)最初的主線：如何更高效地學習英文，如何建立聽說讀寫的長期訓練系統。只是這些年風雨輾轉，我逐漸明白：語言並不只是一門技能，它也是一個人推開世界、整理自己、連結機會、重新出發的門。

所以，這裡有英文學習，也有 AI、創業、寫作、親密關係、失敗復盤和東山再起的片段。如果你只想學英文，可以從英文學習主線開始；如果你正在尋找一種更持久的自我訓練方式，也可以把它當作一份人生進階路線圖。

這份指南不販賣焦慮，也不承諾捷徑。它想交付的是三件事：一套可執行的英文學習系統，一套使用 AI 學習與升級能力的方法，以及一份從低谷重新站起來的真實樣本。

## 📊 全書總覽

先掌握全書骨架：走什麼路、練什麼能力、Day 0 起怎麼做、每週怎麼循環，以及 AI 學習系統如何運作。

### 🗺️ 人生進階路線圖：五個階段

先把輸入打開，再把能力練出來，最後把能力放進真實生活裡檢驗。這是一個會回流的循環，不是一條直線。

```mermaid
graph LR
    Start(["📖 人生<br/>進階指南"])

    A["<b>① 打開輸入</b><br/>━━━━━<br/>用英文連結更大的世界<br/>閱讀與聽力擴大邊界"]
    B["<b>② 訓練輸出</b><br/>━━━━━<br/>口語・寫作・複述<br/>專案與 AI 回饋"]
    C["<b>③ 形成作品</b><br/>━━━━━<br/>文章・專案・報告<br/>產品・課程"]
    D["<b>④ 復盤人生</b><br/>━━━━━<br/>失敗・關係・身體<br/>事業・選擇"]
    E["<b>⑤ 服務現實</b><br/>━━━━━<br/>工作・創業・家庭<br/>鄉土・產業"]

    Start ==> A ==> B ==> C ==> D ==> E
    E -.->|"能力沉澱後，再次擴大輸入"| A

    style Start fill:#e7f5ff,stroke:#1971c2,stroke-width:3px,color:#1971c2
    style A fill:#d3f9d8,stroke:#2f9e44,stroke-width:2px,color:#2f9e44
    style B fill:#ffe8cc,stroke:#d9480f,stroke-width:2px,color:#d9480f
    style C fill:#c5f6fa,stroke:#0c8599,stroke-width:2px,color:#0c8599
    style D fill:#f3d9fa,stroke:#862e9c,stroke-width:2px,color:#862e9c
    style E fill:#fff4e6,stroke:#e67700,stroke-width:2px,color:#e67700
```

### 🎯 英文能力鏈路：七篇怎麼串起來

從校準方向開始，先建立輸入，再練習輸出，最後讓 AI 成為訓練夥伴。**AI 的回饋會回流到單字與弱項**，形成閉環。

```mermaid
graph LR
    subgraph s0["起點：校準方向"]
        U["🧭 認知篇<br/>為什麼學・學到哪"]
        V["📇 單字篇<br/>詞彙量・記憶・複習"]
    end

    subgraph s1["輸入：讓英文進入日常"]
        L["🎧 聽力篇<br/>精聽與泛聽"]
        R["📚 閱讀篇<br/>原版書・文件・社群"]
    end

    subgraph s2["輸出：把理解變成表達"]
        S["🗣️ 口語篇<br/>音標・朗讀・複述"]
        W["✍️ 寫作篇<br/>結構・練習・工具"]
    end

    subgraph s3["場景：AI 當訓練夥伴"]
        AI["🤖 用 AI 學英文<br/>Live・quiz・Canvas"]
    end

    U --> V
    V ==> L
    V ==> R
    L ==> S
    R ==> W
    S --> AI
    W --> AI
    AI -.->|"回饋錯誤<br/>回到弱項再練"| V

    style U fill:#d3f9d8,stroke:#2f9e44,color:#2f9e44
    style V fill:#d3f9d8,stroke:#2f9e44,color:#2f9e44
    style L fill:#e7f5ff,stroke:#1971c2,color:#1971c2
    style R fill:#e7f5ff,stroke:#1971c2,color:#1971c2
    style S fill:#ffe8cc,stroke:#d9480f,color:#d9480f
    style W fill:#ffe8cc,stroke:#d9480f,color:#d9480f
    style AI fill:#f3d9fa,stroke:#862e9c,color:#862e9c
```

### 📅 Day 0 起的 90 天旅程

如果你不知道從哪裡開始，這是一條具體的路徑。每個階段都對應書中的章節，做完一輪再設定下一個 90 天。

```mermaid
graph LR
    D0["<b>Day 0</b><br/>校準方向<br/>━━━━━<br/>讀「認知篇」<br/>選定一個具體目標<br/>不用焦慮偽裝努力"]
    D1["<b>Day 1-7</b><br/>打地基<br/>━━━━━<br/>讀「單字篇」<br/>定下記憶與複習節奏<br/>備一本同步生詞本"]
    D2["<b>Day 8-30</b><br/>打開輸入<br/>━━━━━<br/>讀「聽力篇」「閱讀篇」<br/>精聽與泛聽分開<br/>原版書・文件・社群"]
    D3["<b>Day 31-60</b><br/>練習輸出<br/>━━━━━<br/>讀「口語篇」「寫作篇」<br/>音標・朗讀・複述<br/>每週一篇可檢查寫作"]
    D4["<b>Day 61-90</b><br/>產出作品<br/>━━━━━<br/>讀「用 AI 學英文」<br/>Live 練口語・Canvas<br/>交付一個真實作品"]

    D0 ==> D1 ==> D2 ==> D3 ==> D4
    D4 -.->|"能力沉澱後<br/>設定下一個 90 天"| D0

    style D0 fill:#e7f5ff,stroke:#1971c2,stroke-width:2px,color:#1971c2
    style D1 fill:#d3f9d8,stroke:#2f9e44,stroke-width:2px,color:#2f9e44
    style D2 fill:#fff4e6,stroke:#e67700,stroke-width:2px,color:#e67700
    style D3 fill:#ffe8cc,stroke:#d9480f,stroke-width:2px,color:#d9480f
    style D4 fill:#c5f6fa,stroke:#0c8599,stroke-width:2px,color:#0c8599
```

### 🔁 每週訓練循環：一週怎麼過

90 天是方向，這張圖是執行。**每週只選一個小目標**，最後留下一個可檢查的輸出——不是「我讀了」，而是「我做出了」。

```mermaid
graph LR
    M(["🎯 本週<br/>一個小目標"])
    T1["📥 輸入訓練<br/>聽・讀"]
    T2["📤 輸出練習<br/>說・寫"]
    F["🤖 AI 回饋<br/>只指出最重要的錯"]
    RV["🔁 間隔複習<br/>測驗・卡片・清單"]
    OUT(["📦 一個可檢查<br/>的輸出"])

    M ==> T1
    T1 ==> T2
    T2 ==> F
    F ==> RV
    RV ==> OUT
    OUT -.->|"下週：修正弱項<br/>再設一個小目標"| M

    style M fill:#e7f5ff,stroke:#1971c2,stroke-width:3px,color:#1971c2
    style T1 fill:#d3f9d8,stroke:#2f9e44,color:#2f9e44
    style T2 fill:#ffe8cc,stroke:#d9480f,color:#d9480f
    style F fill:#f3d9fa,stroke:#862e9c,color:#862e9c
    style RV fill:#fff4e6,stroke:#e67700,color:#e67700
    style OUT fill:#c5f6fa,stroke:#0c8599,stroke-width:3px,color:#0c8599
```

### 🤖 AI 學習系統：七個步驟

把 AI 當成完整的學習系統，而不是翻譯機。這套底層方法不只適用英文——程式設計、考試、行業研究都能沿用。

```mermaid
graph TB
    G["① 明確目標<br/>學會什麼・到什麼程度"]
    MAT["② 整理材料<br/>書・課程・文件・影片"]
    EX["③ 分步講解<br/>拆開難點，不直接給結論"]
    OUT["④ 逼你輸出<br/>複述・寫程式・做題・寫文章"]
    FB["⑤ 糾錯回饋<br/>指出最重要的錯，並讓你重做"]
    RV["⑥ 間隔複習<br/>測驗・卡片・清單・復盤"]
    DEL["⑦ 專案交付<br/>做出真實作品"]

    G ==> MAT ==> EX ==> OUT ==> FB ==> RV ==> DEL
    FB -.->|"錯誤回流"| EX
    RV -.->|"遺忘曲線觸發"| OUT
    DEL -.->|"下一個目標"| G

    subgraph apply["同一套方法可套用於"]
        direction LR
        S1["英文"]
        S2["程式設計"]
        S3["考試證書"]
        S4["行業研究"]
        S5["產品方案"]
    end

    DEL --> apply

    style G fill:#e7f5ff,stroke:#1971c2,stroke-width:3px,color:#1971c2
    style MAT fill:#d3f9d8,stroke:#2f9e44,color:#2f9e44
    style EX fill:#e5dbff,stroke:#5f3dc4,color:#5f3dc4
    style OUT fill:#ffe8cc,stroke:#d9480f,color:#d9480f
    style FB fill:#ffe3e3,stroke:#c92a2a,color:#c92a2a
    style RV fill:#fff4e6,stroke:#e67700,color:#e67700
    style DEL fill:#c5f6fa,stroke:#0c8599,stroke-width:3px,color:#0c8599
    style apply fill:#f8f9fa,stroke:#868e96,color:#868e96
```

## 你能獲得什麼

- **一條英文進階主線**：從認知、單字、聽力、閱讀，到口語、寫作和 AI 場景訓練，按能力鏈路逐步推進。
- **一套 AI 學習方法**：把 Gemini、ChatGPT、Claude、NotebookLM、Perplexity、DeepL Write 等工具放進目標、材料、講解、輸出、回饋、複習和專案交付的訓練流程。
- **一份人生復盤樣本**：把學習、創業、失敗、身體垮掉和重新出發放在同一條生命線上，給後來者少走彎路的參照。
- **一組長期主義資源**：詞表、英文材料、AI 資源、舊文歸檔和個人故事，方便反覆回來查閱、復盤和繼續行動。

## 適合誰閱讀

- 想系統提升英文，卻一次次被單字、聽力、口語或寫作攔在門外的人；
- 想把 AI 真正請進學習現場，而不是只讓它偶爾翻譯兩句話、代寫一段文案的人；
- 想重新整理學習節奏、行動系統和長期成長方法的人；
- 對創業、寫作、低谷恢復和個人復盤感興趣，願意從他人的彎路裡借一點光的人；
- 已經吃過“只收藏、不行動”苦頭，想把知識真正變成能力、作品和結果的人。

## 推薦閱讀路線

第一次閱讀時，不必把它當作一本必須從頭翻到尾的書。你可以先問自己：此刻最卡住我的，到底是哪一環？然後沿著下面的路徑進入：

1. **英文學習主線**：如果你不知道怎麼開始，先讀[認知篇](docs/threads/part-1/1-understanding.md)和[單字篇](docs/threads/part-1/2-vocabulary.md)；如果你輸入不夠，讀[聽力篇](docs/threads/part-1/3-listening.md)和[閱讀篇](docs/threads/part-1/4-reading.md)；如果你表達不出來，讀[口語篇](docs/threads/part-1/5-speaking.md)和[寫作篇](docs/threads/part-1/6-writing.md)。
2. **AI 學習與能力升級主線**：如果你想用 AI 學習職業技能、程式設計、寫作、考試證書或行業研究，先讀[使用 AI 學習一切（2026-06 版）](docs/threads/part-3/1-ai-learning.md)，再讀[用 AI 學英文（2026-06 版）](docs/threads/part-1/7-ai.md)看它如何落到具體訓練場景。
3. **人生復盤與創業主線**：如果你想了解這份指南背後的經歷，讀[我的故事](docs/threads/part-2/my-story.md)、[創業篇：從野心到使命](docs/threads/part-2/entrepreneurship.md)和[十年前的部落格歸檔](docs/threads/archive/README.md)，看看一份學習筆記如何慢慢長成一段人生復盤。

如果只想快速開始，建議今天就做三件事：讀完[認知篇](docs/threads/part-1/1-understanding.md)，選定一個具體學習目標，再用[使用 AI 學習一切（2026-06 版）](docs/threads/part-3/1-ai-learning.md)給自己設計一週訓練計畫。

## 如何使用本指南

- **第一次讀**：先按上面的三條主線選一條，不要急著開啟所有連結。
- **按目標查**：遇到具體問題時，把對應章節當成工具箱，例如單字、聽力、AI 學習、寫作或創業復盤。
- **按週執行**：每週只選一個小目標，讀一章，做一個練習，留下一個可檢查的輸出。
- **定期復盤**：隔一段時間回來重讀，你會發現同一段文字在不同階段會給出不同答案。

## 人生進階路線圖

這份指南的底層路徑很簡單：先把輸入開啟，再把能力練出來，最後把能力放進真實生活裡檢驗。

1. **開啟輸入**：用英文連結更大的資訊世界，用閱讀和聽力擴大認知邊界。
2. **訓練輸出**：用口語、寫作、複述、專案和 AI 回饋，把“看懂了”變成“做得出、說得清、寫得明白”。
3. **形成作品**：把學習結果落成文章、專案、報告、產品、課程或一次真實溝通，而不是停留在收藏夾裡。
4. **復盤人生**：把失敗、關係、身體、事業和選擇放回同一條時間線，提煉下一階段的判斷。
5. **服務現實**：把能力用到工作、創業、家庭、鄉土、產業和具體的人身上，讓進階不只發生在腦子裡。

## 英文學習主線

### 起點：先把方向校準

[![understanding](docs/assets/understanding@2x.svg)](docs/threads/part-1/1-understanding.md)

- [認知篇](docs/threads/part-1/1-understanding.md)：先問清為什麼學、學到哪裡、用在何處，避免用焦慮和透支偽裝成努力。

[![vocabulary](docs/assets/vocabulary@2x.svg)](docs/threads/part-1/2-vocabulary.md)

- [單字篇](docs/threads/part-1/2-vocabulary.md)：詞彙是語言的磚石，也是理解世界的鑰匙；這一章處理詞彙量、記憶方法、複習節奏和發音意識這些基礎問題。

### 輸入：讓英文進入日常

[![listening](docs/assets/listening@2x.svg)](docs/threads/part-1/3-listening.md)

- [聽力篇](docs/threads/part-1/3-listening.md)：讓聲音先抵達身體，再抵達理解；這一章區分精聽與泛聽，幫助你選擇材料，逐步適應真實的語速和內容。

[![reading](docs/assets/reading@2x.svg)](docs/threads/part-1/4-reading.md)

- [閱讀篇](docs/threads/part-1/4-reading.md)：閱讀像一條暗河，悄悄滋養詞彙、語感和表達；這一章透過原版書、英文檔案和英文社群建立穩定輸入。

### 輸出：把理解變成表達

[![speaking](docs/assets/speaking@2x.svg)](docs/threads/part-1/5-speaking.md)

- [口語篇](docs/threads/part-1/5-speaking.md)：語言終究要走出口腔，抵達另一個人；這一章從音標、朗讀、複述和真實交流開始，逐步減少“想說但說不出”的卡頓。

[![writing](docs/assets/writing@2x.svg)](docs/threads/part-1/6-writing.md)

- [寫作篇](docs/threads/part-1/6-writing.md)：寫作是把混沌念頭安放到紙面上的過程；這一章用閱讀、練習、交流和工具改進日常寫作與表達結構。

### 英文場景：把 AI 變成聽說讀寫訓練夥伴

[![ai](docs/assets/ai@2x.svg)](docs/threads/part-1/7-ai.md)

- [用 AI 學英文（2026-06 版）](docs/threads/part-1/7-ai.md)：把通用 AI 學習迴圈落到英文聽說讀寫裡：用 `Live` 練口語，用學習工具做 quiz / flashcards，用 Canvas 改寫作，用長期專案沉澱錯誤和表達。

## AI 學習與能力升級

[![ai](docs/assets/ai@2x.svg)](docs/threads/part-3/1-ai-learning.md)

- [使用 AI 學習一切（2026-06 版）](docs/threads/part-3/1-ai-learning.md)：把 AI 當成“目標、材料、講解、輸出、回饋、複習、專案”的學習系統，覆蓋職業技能、程式設計、寫作、考試證書、行業研究和工作產出。

## 擴展內容

[![word-list](docs/assets/word-list@2x.svg)](docs/threads/word-list/Common.md)

- [單字表（Word Lists）](docs/threads/word-list/Common.md)：把散落在不同場景裡的詞語收束成冊，覆蓋通用英文、程式語言、Prompt 和 Vibe Coding 等方向。

[![扯淡篇封面](docs/assets/Others@2x.svg)](docs/threads/part-2/x-misc.md)

- [扯淡篇](docs/threads/part-2/x-misc.md)：一些關於學習、培訓、裝置選擇和個人經歷的雜談，輕一點，也真一點。
- [Week 1](docs/threads/part-4/week-1.md)：一組關於睡眠、生活方式和壓力處理的英文練習內容，把語言練習放回真實生活。

## AI 學習與實踐

AI 是這個時代遞到普通人手裡的一把新工具。它可以只是玩具，也可以成為學習、表達、生產和產業升級的槓桿；關鍵在於，我們是否真的把它用到真實問題裡。

我更關心的不是“今天哪個模型最火”，而是一個普通人如何藉助 AI 提高學習效率、表達品質、工作產出和商業判斷。工具會更替，能力會沉澱；真正值得投資的是後者。

下面這幾件，是我沿著這個判斷自己在做的事——既是工具，也是我對“AI 如何真正落到普通人手裡”的回答。

### 中國詞元雲：[token.love](https://token.love)

[token.love](https://token.love)（中國詞元雲）面向開發者、團隊和組織，提供統一 AI 智慧網關：用一套 OpenAI 相容 API 接入國產與全球大模型，把模型、金鑰、配額、計費、路由和可觀測性收進同一個主控台。它支援按成本、延遲與可用性智慧選路，單點故障毫秒級自動切換，並讓每次呼叫、用量和花費都有據可查。

對個人開發者，它降低接入多模型的門檻；對企業與央國企、黨政客戶，它支援私有化、離線部署和資料不出域，讓 AI 能力進入真實業務，而不是停在演示頁面。

![token.love 產品頁面展示](docs/assets/token-love-domain.jpg)

### AI 資源庫：[ku0.com - 庫](https://ku0.com)

如果你在實踐本指南的 AI 學習方案時，需要更穩定、更可信的 AI 帳戶與介面資源，可以瞭解：[ku0.com](https://ku0.com)。好的工具不必喧譁，它只需要在你真正要用的時候，可靠地站在那裡。

一個現實建議：不要把時間浪費在反覆找工具、換工具、比較工具上。先建立訓練流程，再選擇能穩定支撐流程的資源。

### 最新動態：AI 賦能實體經濟

2026 年 6 月 16 日，我以中國詞元雲計算有限公司董事長的身分，受杭州阿里巴巴邀請，前往阿里雲杭州總部參觀考察。

![參觀阿里雲杭州總部](docs/assets/aliyun-hangzhou-2026-06-16-1.jpg)

這次參訪讓我更加堅定：AI 不應該只停留在概念裡，也不應該只是少數人手裡的玩具。真正有價值的 AI，要走進產業，走進土地，走進千家萬戶的真實生活。

![瞭解千問大模型](docs/assets/aliyun-hangzhou-2026-06-16-2.jpg)

接下來，我希望繼續探索 AI 賦能農、林、牧、漁等實體產業的具體路徑，支援實體經濟發展。尤其是在農村合作社方向，我也計畫開辦 AI 免費培訓，讓更多一般民眾能真正理解 AI、使用 AI，用技術提高生產效率、拓寬經營思路。技術若不能照見田野、車間和尋常日子，便還沒有完成它應有的抵達。

更多近況可見：[我的故事](docs/threads/part-2/my-story.md)。

## 為什麼值得收藏

這不是一篇讀完就翻篇的文章，而是一份會隨經歷、工具和時代繼續生長的筆記。它會更新，也值得你隔一段時間回來重讀——上一次卡住你的地方，這一次也許就通了。

如果它對你有用，歡迎收藏、轉發，或把其中某一章發給正在卡住的朋友。好的內容不該只停在瀏覽器分頁裡，它應該走進一個人的行動。

## 人生進階與個人復盤

這份指南最初並不是一個宏大的計畫，而是來自一個很具體、也很溫柔的問題。

2017 年 7 月初，正在備考托福的 `W.` 問我：**如何高效學習英文？**

我把自己的學習經驗整理成短文，後來逐步擴展成這份指南。英文仍然是起點，但真正長期的問題早已不只是“怎麼學英文”，還包括如何認識自己、訓練自己、修復自己，並把能力用在真實生活裡。

我的 QQ 是 `397865076`（qid：`tokencloud`），也歡迎來我的 [QQ 空間](https://user.qzone.qq.com/397865076) 逛逛。

謹以此獻給我曾經的摯愛 `W.`。有些故事曾經適合放在開頭，如今更適合退到文字深處，等願意瞭解背景的人慢慢讀到那裡。

> 我們每個人都生活在各自的過去中，人們會用一分鐘的時間去認識一個人，用一小時的時間去喜歡一個人，再用一天的時間去愛上一個人，到最後呢，卻要用一輩子的時間去忘記一個人。

相關內容：

- [我的故事](docs/threads/part-2/my-story.md)：創業失敗、身體垮掉、沉寂數年後重新出發的個人復盤。
- [創業篇：從野心到使命](docs/threads/part-2/entrepreneurship.md)：從第一次把自己推向市場，到重新理解創業、現金流、責任和使命。
- [十年前的部落格歸檔](docs/threads/archive/README.md)：更早時期的寫作、觀察和生活記錄，像舊抽屜裡翻出的信，也像來路上的座標。
- [離譜的前女友們](https://github.com/byoungd/how-to-find-love)：關於愛情經歷的番外篇。

## 英文程度等級

![CEFR@2x.png](docs/assets/CEFR@2x.png)

> 本圖主要參考 [Global scale - Table 1 (CEFR 3.3): Common Reference levels](https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale)

## 特色

![特色介紹](docs/assets/feature.svg)

## 線上閱讀

- 知乎 [離譜的英文學習指南](https://zhuanlan.zhihu.com/p/444211376)
- GitHub Pages [人生進階指南](https://byoungd.github.io/up/#/)
- GitHub 倉庫 [byoungd/up](https://github.com/byoungd/up)

## 轉載宣告

轉載本指南時，請註明作者與 GitHub 連結，謝謝！

## 協議/License

本作品採用創用 CC 姓名標示-非商業性 4.0 國際授權條款進行許可。

<a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/"><img alt="創用 CC 授權條款" style="border-width:0" src="https://i.creativecommons.org/l/by-nc/4.0/88x31.png" /></a> <a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/"></a>

## 關於本台灣版本（About this Taiwan edition）

- **來源**：[byoungd/up](https://github.com/byoungd/up)（簡體中文原版），完整保留上游 git 歷史，可持續同步更新。
- **授權**：沿用原作 [創用 CC 姓名標示─非商業性 4.0 國際](https://creativecommons.org/licenses/by-nc/4.0/deed.zh_TW)（CC BY-NC 4.0）。
- **轉換流程**（四層，見 [`scripts/`](scripts/)）：
  1. **專有名詞保護** — 先把公司名/人名換成哨符再轉換，避免語意被破壞（例：`字節跳動` 曾被誤轉為 `位元組跳動`）
  2. [OpenCC](https://github.com/BYVoid/OpenCC) `s2twp` — 字元與基本台灣用語
  3. [`tw-dict.txt`](scripts/tw-dict.txt) — 台灣用語詞典（單字、履歷、國中、品質、透過…），以 fixpoint 迭代套用，處理規則彼此連鎖的情況
  4. **一對多字元修正** — 修正 OpenCC 選錯的字，共 13 組：`只/隻`、`制/製`、`週/周`、`後/后`、`乾/幹/干`、`裡/里`、`麵/面`、`準/准`、`複/復`、`髮/發`、`媽/嗎`、`臺/台`、`檯/台`
- **重跑方式**：`python3 scripts/zh-TW-convert.py`（需先安裝 OpenCC；macOS 可用 `brew install opencc`，其他平台請依 [OpenCC 官方文件](https://github.com/BYVoid/OpenCC) 安裝）
  - `--dry-run` 只報告不改檔｜`--report` 列出語境相依詞供人工判斷
- **回歸測試**：`python3 scripts/test_convert.py` — 57 項測試，其中 **25 項為誤傷測試**，確保「一隻貓」「周長」「皇后」「牛肉麵」「這只不過」「批准」「運算力」等正確用法不會被規則改壞。
- **轉換範圍**：只跑 `docs/`（排除 `docs/en/` 英文版）。本檔（根目錄 README）刻意不納入自動轉換 —— 它含有轉換規則的描述文字，一併轉換會讓規則說明本身變成自我矛盾的內容。
- **回報問題 / 補充用語**：歡迎至 [Issues](https://github.com/tboydar/up-zh-TW/issues) 提出，或直接編輯 [`scripts/tw-dict.txt`](scripts/tw-dict.txt)。

### 專案結構與本地預覽

```text
.
├── README.md              # 倉庫首頁與台灣版說明
├── SUMMARY.md             # 倉庫首頁視角的章節索引
├── MAINTENANCE.md         # 內容維護與釋出前檢查清單
├── docs/                  # 正體中文內容與 Docsify 站點
│   ├── threads/           # 章節正文
│   ├── assets/            # 圖片與 SVG 素材
│   └── en/                # 英文版入口與已翻譯章節
└── scripts/               # 台灣用語轉換、審校與內容檢查腳本
```

若想在本地預覽 Docsify 站點，可使用任一靜態伺服器，例如：

```bash
python3 -m http.server --bind 127.0.0.1 8000 --directory docs
```

然後開啟 `http://127.0.0.1:8000/#/`。

提交內容修改前，建議執行：

```bash
python3 scripts/test_convert.py
python3 scripts/test_check_zh_tw.py
python3 scripts/check_zh_tw.py
node scripts/check-content.mjs
```

需要安裝 [OpenCC](https://github.com/BYVoid/OpenCC) CLI（`brew install opencc` 或 `apt-get install opencc`）。`scripts/check_zh_tw.py` 會用同一套轉換流程重掃 `docs/` 非英文 Markdown，列出尚未台灣化或混入簡體的行；已人工確認保留的專名與語境用法登錄在 [`scripts/zh-tw-exceptions.json`](scripts/zh-tw-exceptions.json)。貢獻流程、例外清單格式與審校方式見 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

### 轉換流程圖解

```mermaid
graph TB
    SRC[("📄 上游簡體原文<br/>byoungd/up")]

    P1["🛡️ ① 專有名詞保護<br/>公司名・人名 → 哨符<br/>避免『字節』→『位元組』"]
    P2["🔄 ② OpenCC s2twp<br/>字元與基本台灣用語"]
    P3["📖 ③ 台灣用語詞典<br/>單字・履歷・國中・透過<br/>fixpoint 迭代處理連鎖規則"]
    P4["🔧 ④ 一對多字元修正<br/>共 13 組易錯字<br/>只隻・制製・週周・後后・乾幹<br/>裡里・麵面・準准・複復<br/>髮發・媽嗎・臺台・檯台"]
    P5["♻️ 還原專有名詞"]

    OUT[("🇹🇼 正體中文台灣版")]
    TEST{{"🧪 回歸測試 57 項<br/>含 25 項誤傷測試"}}
    REV["📋 tw-review.txt<br/>語境相依詞<br/>不自動換，人工判斷"]

    SRC ==> P1 ==> P2 ==> P3 ==> P4 ==> P5 ==> OUT
    OUT --> TEST
    TEST -.->|"失敗則修規則<br/>重跑"| P3
    P3 -.-> REV

    UP["⬆️ 上游更新時"] -.->|"git fetch upstream<br/>重跑同一套規則"| SRC

    style SRC fill:#f8f9fa,stroke:#868e96,color:#868e96
    style P1 fill:#ffe3e3,stroke:#c92a2a,color:#c92a2a
    style P2 fill:#e7f5ff,stroke:#1971c2,color:#1971c2
    style P3 fill:#d3f9d8,stroke:#2f9e44,color:#2f9e44
    style P4 fill:#ffe8cc,stroke:#d9480f,color:#d9480f
    style P5 fill:#ffe3e3,stroke:#c92a2a,color:#c92a2a
    style OUT fill:#c5f6fa,stroke:#0c8599,stroke-width:3px,color:#0c8599
    style TEST fill:#f3d9fa,stroke:#862e9c,color:#862e9c
    style REV fill:#fff4e6,stroke:#e67700,color:#e67700
    style UP fill:#f8f9fa,stroke:#868e96,color:#868e96
```



> **保留原貌的部分**：作者的個人經歷、語氣與文化脈絡（如中國大陸的創業背景、備案制度、平台名稱）均予保留，本版本只做語言在地化，不改寫作者的敘事聲音。
>
> **語境相依詞**（如「大數據」為 big data 專有名詞、「資料」指統計數字時）保留原貌，僅以 [`scripts/tw-review.txt`](scripts/tw-review.txt) 標記供人工判斷。

## 在地化審校練習：同一個詞的兩種意思

[OpenCC](https://github.com/BYVoid/OpenCC) 能處理地區用詞，本書還有自己的[轉換詞典](scripts/tw-dict.txt)與[人工複核清單](scripts/tw-review.txt)。以「質量」為例，兩份清單都收錄這個詞。詞典註解記錄了當時書稿的五處用法，新增物理或科技章節後仍要重讀上下文。

| 自擬原句 | 台灣版建議 | 判斷依據 |
| --- | --- | --- |
| 這段影片的質量很好。 | 這段影片的品質很好。 | 評述作品的好壞 |
| 樣品的質量是 500 公克。 | 保留「質量」。 | 物理量有明確單位 |
| 今天訪問了三位作者。 | 保留「訪問」。 | 對象是人 |
| 這個帳號可以訪問資料庫。 | 這個帳號可以存取資料庫。 | 描述系統存取權限 |

審校時可以同時搜尋「質量」和「品質」。只找原詞會漏掉已被自動轉換、需要改回來的句子。

## 特別宣告

不少熱心的朋友來信說，這份指南寫得用心，對他們的英文學習和人生進階頗有助益，希望能有所讚賞。

**命運已經給了離譜諸多額外的饋贈，便不再需要其他獎賞**。

在此統一宣告：**本指南不接受、也不需要金錢上的贊助**。

請把那些原本想用來讚賞的零錢，拿去給自己買幾本好書。書頁翻動時，風會自己進來。

    學習，難道不是人生最棒的樂趣麼？

> Cheers and Enjoy :)
