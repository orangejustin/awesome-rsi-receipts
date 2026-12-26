<p align="center">
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="assets/logo.svg" alt="Awesome RSI Receipts 標誌：循環箭頭裡一張打了勾的收據" width="112"></a>
</p>

<h1 align="center">Awesome RSI Receipts</h1>

<a name="what-changed-who-checked-it-and-what-broke"></a>
<h3 align="center"><!-- tagline -->改了什麼，誰查證過，哪裡退步了。<!-- /tagline --></h3>

<!-- pitch -->
<p align="center">
  <b>聲稱能自我改進的 AI 代理，常常帶著亮眼的數字。本清單用同一套問題檢視每一則主張。</b><br>
  每條證據記錄都寫明改了什麼、誰查證過，以及離開調校用的任務後，提升還在不在。<br>
  另附論文、程式碼庫和文章，幫你打造自己的迴圈：執行者、沙箱、評測、審查者和人工把關。
</p>
<!-- /pitch -->

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="https://img.shields.io/badge/website-live-e8e2d6?labelColor=5e5c56" alt="網站"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml/badge.svg" alt="驗證"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml/badge.svg" alt="連結檢查"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-rsi-receipts?label=updated&color=e8e2d6&labelColor=5e5c56" alt="最近更新"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-e8e2d6?labelColor=5e5c56" alt="授權：MIT"></a>
</p>

<p align="center"><sub><!-- counts -->16 條證據記錄 · 145 篇論文 · 10 個程式碼庫 · 52 篇文章 · 3 則貼文<!-- /counts --> · <a href="#how-entries-are-chosen">收錄標準</a></sub></p>

<p align="center">
  <b><a href="https://orangejustin.github.io/awesome-rsi-receipts/">網站</a></b> &nbsp;·&nbsp;
  <b><a href="#start-here">從這裡開始</a></b> &nbsp;·&nbsp;
  <b><a href="#receipts">證據記錄</a></b> &nbsp;·&nbsp;
  <b><a href="#sources">資料來源</a></b> &nbsp;·&nbsp;
  <b><a href="#build-a-loop-who-does-what">搭一個迴圈</a></b> &nbsp;·&nbsp;
  <b><a href="AGENTS.md">給代理看（英文）</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">參與貢獻</a></b>
  <br>
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>繁體中文</b>
</p>

**這裡有九項自我改進收益在調校任務之外測過，沒有一項處處站得住。** 一個在 HotpotQA 上調校的執行框架（harness），[在 HotpotQA 測試集上提高了 12.34 分，換到 MuSiQue 提高 10.83 分，換到 DeepSearchQA 卻下降了 14.00 分](receipts/flashrsi-gepa.md)。[一個會改寫自身程式碼的程式設計代理](receipts/darwin-godel-machine.md)把通過率從 20% 提高到 50%，但只測了 SWE-bench Verified 500 道題中的 200 道。[一個改進程式](receipts/stop.md)用強模型時越改越好，換成弱模型卻越改越差。

本清單收集 AI 代理「遞迴自我改進」（RSI）主張背後的證據，幫你判斷哪些做法值得搬進自己的迴圈，以及搬之前該怎麼測。每一條都寫明來源發現了什麼、證據到哪裡為止。想把這個儲存庫交給自己的代理去讀？讓它從 [AGENTS.md](AGENTS.md) 開始：裡面有按問題整理的索引和 16 條規則，每條都附了出處。

<table>
  <tr>
    <td width="25%" valign="top"><b>🧾 判斷一項主張</b><br>每條<a href="#receipts">證據記錄</a>都對一項自我改進主張問同樣的七個問題，並寫下哪些地方沒有成立。從中能看出<a href="#what-the-receipts-show">四條經驗</a>。</td>
    <td width="25%" valign="top"><b>🛠️ 搭一個迴圈</b><br><a href="#build-a-loop-who-does-what">誰負責什麼</a>把協調者、執行者、沙箱、評測、審查和人工把關，各自對應到檢驗過它的資料。</td>
    <td width="25%" valign="top"><b>🤖 交給你的代理</b><br><a href="AGENTS.md">AGENTS.md</a> 告訴代理怎麼對照你的專案讀這份清單：先找到問題，再讀出處，最後提出一處改動和檢驗它的辦法。</td>
    <td width="25%" valign="top"><b>🌐 線上瀏覽</b><br><a href="https://orangejustin.github.io/awesome-rsi-receipts/">網站</a>可以搜尋，可以按類型和小節篩選，每一頁都有 English、簡體中文和繁體中文。</td>
  </tr>
</table>

**離線試一試**（Python 3.9+，不用安裝相依套件，也不需要 API 金鑰）：

```sh
python3 compare.py examples/library-search.json
```

兩個版本都通過了 4 項合成任務中的 2 項，但有一項由失敗轉為通過，另一項則由通過轉為失敗。把自己的修改前後結果交給這個指令稿，就能看到哪些任務發生了翻轉，以及這種差異是否可能只是巧合。

<a name="contents"></a>

## 目錄

- [從這裡開始](#start-here)
- [最近更新](#whats-new)
- [證據記錄說明了什麼](#what-the-receipts-show)
- [搭一個迴圈：誰負責什麼](#build-a-loop-who-does-what)
- [證據記錄](#receipts)
- [資料來源](#sources)
  - [更簡單的基準方法能做到同樣好嗎？](#would-a-simpler-baseline-do-as-well)
  - [基準真的測到了你想測的能力嗎？](#is-the-benchmark-measuring-what-you-think)
  - [差異大於雜訊嗎？](#is-the-difference-bigger-than-the-noise)
  - [提升能遷移並持續嗎？](#does-the-gain-carry-over-and-keep-going)
  - [能修改自身的代理](#agents-that-edit-themselves)
  - [搜尋與回饋](#search-and-feedback)
  - [執行框架設計](#harness-design)
  - [編排多個代理](#orchestrating-several-agents)
  - [沙箱：別讓代理碰到評分器](#sandboxes-keep-the-grader-out-of-reach)
  - [審查與測試](#reviewers-and-tests)
  - [自己寫評測](#writing-your-own-eval)
  - [什麼時候該由人決定？](#when-should-a-human-decide)
  - [一個代理還是多個？](#one-agent-or-many)
  - [人人都可驗證的結果](#results-anyone-can-check)
  - [AI 能做 AI 研究嗎？](#can-ai-do-ai-research)
  - [模型權重](#weights)
  - [風險與治理](#risk-and-governance)
  - [相關清單](#related-lists)
- [製作自己的證據記錄](#make-your-own-receipt)
- [收錄標準](#how-entries-are-chosen)
- [貢獻](#contributing)

<a name="start-here"></a>

## 從這裡開始

先找到你的迴圈遇到的問題。每一行寫了最先該改什麼、證據在哪裡。完整的索引、16 條規則和各自的出處都在 [AGENTS.md](AGENTS.md)。

| 如果你的迴圈 | 先改這裡 | 去讀 |
| --- | --- | --- |
| 因為分數變高就留下改動 | 跑之前先寫好保留規則，再在沒參與挑選的任務上逐題重測 | [FlashRSI](receipts/flashrsi-gepa.md)、[Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)、[製作自己的證據記錄](#make-your-own-receipt) |
| 讓代理看得到測試、分數或金鑰 | 把它們移出執行者的沙箱，用代理從沒見過的輸入來評分 | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)、[沙箱](#sandboxes-keep-the-grader-out-of-reach) |
| 審查者太嚴，或者老是漏問題 | 把它反覆提的意見寫成測試或 lint 規則，並讓它審查時看不到程式設計代理的上下文 | [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)、[OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)、[審查與測試](#reviewers-and-tests) |
| 沒說清哪些事要人批准 | 跑之前按風險定好核准規則，無法撤銷的操作一律留給人 | [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)、[什麼時候該由人決定？](#when-should-a-human-decide) |
| 同時跑好幾個代理 | 每個用自己的 worktree，限制它們互相能看到多少，並和同等預算下的單個代理比一比 | [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)、[搭一個迴圈](#build-a-loop-who-does-what) |
| 執行框架越堆越多 | 為舊模型寫的規則一次刪一條，每刪一條都測一遍 | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)、[執行框架設計](#harness-design) |
| 準備照搬別人的方法，或者要換模型 | 先用自己的模型、按自己的保留規則跑一遍 | [ADAS](receipts/adas.md)、[證據記錄說明了什麼](#what-the-receipts-show) |

<a name="whats-new"></a>

## 最近更新

- **2026-12-26** · [#23](https://github.com/orangejustin/awesome-rsi-receipts/pull/23)：新增 7 篇 12 月的自我改進論文：代理改自己的執行框架、後來再也找不到提升的基準，留用的改動有多少只是運氣好，要達到某個容許誤差得跑多少次評測，數一數改動新弄錯了什麼，迴圈自己的回饋怎麼出錯，代理試圖拿評測題來訓練，以及帶封存測試集的巢狀迴圈。
- **2026-12-26** · [#22](https://github.com/orangejustin/awesome-rsi-receipts/pull/22)：新增 17 個來源，大多來自 10 月到 12 月：AI 審查者怎麼漏掉 bug、輕信 PR 自己的說法、一審就是五十輪，批准自動化以後人少說了什麼，警報在送到人手裡之前怎麼丟掉，代理執行過卻沒寫進修補程式的程式碼，不公平的測試和開放式任務怎麼評分，會過時的記憶，不同執行框架的越界差別，以及三項在同一個模型或同樣預算下比較通用代理、專用代理和多代理團隊的研究。
- **2026-12-24** · [#21](https://github.com/orangejustin/awesome-rsi-receipts/pull/21)：新增兩個基準，測的是代理搭建或改進其他代理的能力。AIE-Bench 裡，把沒改過的代理多跑幾次，就能解釋其中一項提升的一大部分；AgentSWE 裡，在可見案例上接近滿分的作品，大多過不了保留案例。
- **2026-12-24** · [#20](https://github.com/orangejustin/awesome-rsi-receipts/pull/20)：新增 8 篇 12 月論文：基準評分器多常拒掉對的、放過錯的，用同一個分數挑選又接受改動會把提升高估多少，換了模型之後執行框架的哪些部分還管用，會把代理自己寫的好規則拒掉的關卡，評判偏寬時很難清掉的有害 skill，AGENTS.md 裡過時的說明，代理叢集怎麼分工，以及一個會改自己權重的模型。
- **2026-12-24** · [#19](https://github.com/orangejustin/awesome-rsi-receipts/pull/19)：新增 10 個來自各家公司官網的來源，大多發布於 12 月：Anthropic 和 OpenAI 說該怎麼為 Opus 5.6 和 GPT-6 Astra 精簡執行框架，代理跑實驗時研究員漏看了什麼，多個代理共用工作時的規則，團隊變大有多大幫助，Google 一個會拒掉暗藏危害的提升的原型，由七個代理團隊做出來的 Android 應用，Anthropic 的 AI 研究裡代理做了多少，新模型用於能力研究前的等待期，以及 OpenAI 最新系統卡裡的自我改進結果。
- **2026-12-21** · [#17](https://github.com/orangejustin/awesome-rsi-receipts/pull/17)：新增 7 篇 12 月論文，談迴圈、沙箱和審查會在哪裡失靈：上下文壓縮把代理困在迴圈裡，沙箱太乾淨、看不出換台機器會失敗，用一條埋入的規則代表其他規則，把評判模型之間的分歧當警報，在評判模型下學到的偏見，把關模型該不該看代理的解釋，以及讓模型主管 AI 開發時它願意冒多大風險。
- **2026-12-17** · [#14](https://github.com/orangejustin/awesome-rsi-receipts/pull/14)：新增 [AGENTS.md](AGENTS.md)，給替自己專案讀這份清單的代理用：按問題整理的索引和 16 條規則；本頁開頭也改成從問題出發。
- **2026-12-17** · [#15](https://github.com/orangejustin/awesome-rsi-receipts/pull/15)：新增 11 篇 12 月論文，其中 4 篇放進「審查與測試」，談審查者和驗證器多常錯拒或錯放（RSI-Audit、FalseLead、驗證器判定、驗證器錯誤放行）；另有抗雜訊的接受規則（Onus）、記憶與直接重新取樣的比較、環境悄悄改變、自我改進迴圈的統合分析、token 成本、不靠自我診斷的修復，以及並行代理之間的合併衝突。
- **2026-12-17** · [#13](https://github.com/orangejustin/awesome-rsi-receipts/pull/13)：在「什麼時候該由人決定？」裡新增 Anthropic 的 Rethinking Claude Code best practices。
- **2026-12-16** · [#12](https://github.com/orangejustin/awesome-rsi-receipts/pull/12)：在「執行框架設計」裡新增 HER-Bench，在「編排多個代理」裡新增 Anthropic 重新設計原始碼管理的文章，在「審查與測試」裡新增 SCATE。
- **2026-12-13** · [#11](https://github.com/orangejustin/awesome-rsi-receipts/pull/11)：12 月上半月新增 21 條來源：11 篇論文、9 篇文章和 1 則貼文，涉及接受規則與雜訊、叢集的可見性、評判模型組合、執行框架對比、一起沙箱事件，以及幾套新的 AI 研究基準。
- **2026-12-10** · [#8](https://github.com/orangejustin/awesome-rsi-receipts/pull/8)：在「AI 能做 AI 研究嗎？」裡新增 RSI-Infra Bench，並註明每項任務只跑一次、總分會重新擬合。
- **2026-12-10** · [#7](https://github.com/orangejustin/awesome-rsi-receipts/pull/7)：在「模型權重」裡新增 Weight Space Labs 的 Theta，歸為迭代模型的工具，而不是自我改進的證據。
- **2026-12-10** · [#6](https://github.com/orangejustin/awesome-rsi-receipts/pull/6)：在「執行框架設計」裡新增 Anthropic 的 Unhobbling agent harnesses，在「編排多個代理」裡新增費馬最後定理的兩次形式化；拿掉 Stars 徽章。
- **2026-12-09** · [#3](https://github.com/orangejustin/awesome-rsi-receipts/pull/3)：在「執行框架設計」裡新增 Freehand，一個幾乎把所有決定都交給模型的執行框架。
- **2026-12-09** · [#2](https://github.com/orangejustin/awesome-rsi-receipts/pull/2)：新增 47 條資料；新增六個小節，講多個代理組成的自我改進迴圈怎麼跑（編排、沙箱、審查與測試、自己寫評測、什麼時候由人決定、一個還是多個）；新增一條證據記錄，記錄外部團隊對 Hyperagents 消融實驗的重跑；新增一張分工圖和一個最小可用的迴圈，說明迴圈裡誰負責什麼；重做首頁；上線網站。
- **2026-11-22** · [#1](https://github.com/orangejustin/awesome-rsi-receipts/pull/1)：釋出 15 條證據記錄、按問題分組的資料來源，以及保證內容可靠的檢查腳本。

<a name="what-the-receipts-show"></a>

## 證據記錄說明了什麼

1. **在別人重跑之前，把結果當作作者自己的說法。** 16 條證據記錄裡，11 條只能依據作者自己的報告。3 條有別人重跑過，1 條有人根據公開結果重新算過，只有 [AlphaEvolve](receipts/alphaevolve.md) 一條的結果任何人都能自己驗證。
2. **每個留下來的改動，都要在挑選它的任務之外再測一遍。** 有 9 條記錄在篩選改動所用的任務之外也做了測試，其中 7 條有得有失，2 條提升未能維持。
3. **先給舊版本同樣的預算，再把功勞記給新方法。** 更簡單的基線常常能解釋很大一部分提升。在相同的搜尋空間下，[簡單基線就能追平甚至超過](receipts/simple-baselines.md)已發表的程式碼演化方法。在 Terminal-Bench 上，執行框架演化[比不過讓原框架多試幾次](receipts/matched-budget.md)，不過在長時程遊戲裡方向相反。在一項「從失敗中整理筆記」的研究裡，[不看失敗、只是多試幾次並留下得分更高的筆記](receipts/failure-traces.md)，就拿到了約 60% 的總提升；看到失敗只多出 4.0 個百分點。
4. **照搬別人的方法之前，先用自己的模型和公平的基線跑一遍。** 換別人來跑，結論就變了。換了模型之後，在一個競爭團隊的重跑裡，[ADAS](receipts/adas.md) 的平均分低於普通的思維鏈。[外部團隊對 Hyperagents 的重跑](receipts/hyperagents-rerun.md)發現，只在提示詞裡加一句話，論文歸功於自我改進的差距就大幅縮小。

<a name="build-a-loop-who-does-what"></a>

## 搭一個迴圈：誰負責什麼

由多個代理組成的自我改進迴圈，通常有七項工作。一個工具可以兼做好幾項，但每一項都要先回答兩個問題：它能看到什麼？它能改動什麼？

```mermaid
flowchart LR
  you(["你：目標、預算、去留標準"]) --> orch["協調者"]
  orch --> work
  subgraph box ["沙箱：碰不到測試和分數"]
    work["執行者，各用一個 worktree"]
  end
  work --> evals["測試和保留集評測"]
  evals --> rev["審查者，不共享上下文"]
  rev -- "打回" --> orch
  rev -- "通過" --> gate{"人工把關"}
  gate -- "合併" --> keep[("保留的改動和它的證據記錄")]
  keep -. "下一輪" .-> orch
```

| 工作 | 做什麼 | 資料裡的提醒 | 先讀 |
| --- | --- | --- | --- |
| **你** | 第一次執行之前，定好目標、預算和改動的去留標準 | 人是在打分的過程中形成評分標準的，所以標準會漂移 | [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1) |
| **協調者** | 拆分工作、啟動執行者，執行者回報時再醒來 | Orca 的執行者即使結果很差，也會把任務報為成功 | [Orca](https://github.com/stablyai/orca)、[Symphony](https://openai.com/index/open-source-codex-orchestration-symphony) |
| **執行者** | 動手改，每個執行者用自己的 worktree | Codex CLI 裡的平行子代理提升約 1 到 5 分，成本最高到 3.8 倍 | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)、[Parallel subagents](https://arxiv.org/abs/2611.33893v1) |
| **沙箱** | 讓測試、分數和金鑰都在執行者夠不著的地方 | 測試和需求說明互相矛盾時，GPT-5 在其中一個變體上走捷徑的比例達 54.0% | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)、[Claude Code 沙箱](https://www.anthropic.com/research/claude-code-sandboxing) |
| **測試和評測** | 在沒用來調校的任務上，判斷改動是否真的更好 | 沿用舊版本的校準，LLM 評審的比較誤差從 3.8 分升到 19.5 分 | [SAGE](https://arxiv.org/abs/2609.36043v1)、[Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)、[compare.py](compare.py) |
| **審查者** | 找出測試漏掉的問題，不帶程式設計代理的上下文 | 在真實的 pull request 裡，八個模型只找出人工標註問題的 15–31% | [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)、[Cognition](https://cognition.com/blog/multi-agents-working) |
| **人工把關** | 批准合併、花錢，以及一切撤銷不了的操作 | 一個分類器把關，放過了 17% 的真實越權操作 | [Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode)、[HiL-Bench](https://arxiv.org/abs/2604.09408v4) |

哪個工具承擔哪項工作，由你決定。在下面的資料裡，Claude Code 和 Codex 既當主代理也當執行者，Orca 和 Symphony 當協調者，Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack) 把爬山式迭代、多模型同台競爭和 swarm 模式都做成了技能。它們都沒有拿出和單個代理的對照實驗。完整的證據見[編排多個代理](#orchestrating-several-agents)到[一個代理還是多個？](#one-agent-or-many)這幾節。

**最小可用的迴圈**

1. 第一次執行之前，先寫下去留標準：用哪些保留任務、跑幾次、要贏多少。記下任務 ID。
2. 保留任務和評分器放在所有執行者的 worktree 和沙箱之外。
3. 每個執行者用自己的 worktree。協調者只看它們的回報，不看中間過程。
4. 在沙箱外跑測試和保留集評測，再用 `python3 compare.py before-after.json` 比較改動前後。如果改動弄壞了你說要保住的任務，就不要它。
5. 通過的改動交給一個不和執行者共享上下文的審查者。合併、花錢和一切撤銷不了的操作，由人批准。
6. 提交改動時附上它的證據記錄：任務 ID、哪些任務翻轉了，以及 `sign_test_p`。

<a name="receipts"></a>

## 證據記錄

判斷一項自我改進實驗能說明什麼，先看兩個面向。一是**改了什麼**：單一答案、程式、可重複使用的執行框架、模型權重，還是改進程式本身？二是**誰查證過**：只有作者報告，有人根據公開結果重新計算，有人獨立重跑，還是任何人都能驗證產物？目前的證據分布如下：

<!-- grid -->
| | 作者報告 | 根據公開結果重新計算 | 獨立重跑 | 任何人都能查證產物 |
| --- | :---: | :---: | :---: | :---: |
| **單一答案** | · | · | 1 | · |
| **程式或證明** | 1 | · | · | 1 |
| **可重複使用執行框架** | 6 | 1 | 1 | · |
| **模型權重** | 1 | · | · | · |
| **改進程式本身** | 3 | · | 1 | · |
<!-- /grid -->

大多數證據集中在第一欄。最後一列才是「遞迴」的關鍵：變得更好的是改進程式本身。這一列目前只有一項經過作者以外的人檢驗：[外部團隊的重跑](receipts/hyperagents-rerun.md)，沒有發現改進程式穩定地變強。

<!-- ledger -->
| 證據記錄 | 採信前先問 | 改了什麼 | 誰查證過 | 遷移表現 |
| --- | --- | --- | --- | --- |
| [The AI Scientist：外部評估發現了什麼](receipts/ai-scientist.md) · 2025 | 獨立評估者親自執行系統時，發現了什麼？ | 單一答案 | 獨立重跑 | 未測試 |
| [AlphaEvolve：哪些結果可以親自查證](receipts/alphaevolve.md) · 2025 | 不必相信作者，讀者也能驗證哪些結果？ | 程式或證明 | 任何人都能查證產物 | 未測試 |
| [程式碼演化與簡單基準方法的對照](receipts/simple-baselines.md) · 2026 | 起作用的是搜尋方法，還是問題的設定方式？ | 程式或證明 | 作者報告 | 未測試 |
| [ADAS：獨立重跑時縮水的效益](receipts/adas.md) · 2024 | 換一個執行模型、保持相同預算，搜尋得到的代理還表現更好嗎？ | 可重複使用執行框架 | 獨立重跑 | 有得有失 |
| [Darwin Gödel Machine：在任務子集上從 20% 到 50%](receipts/darwin-godel-machine.md) · 2025 | 換到完整基準、其他模型或其他基準，還剩多少效益？ | 可重複使用執行框架 | 作者報告 | 有得有失 |
| [Huxley-Gödel Machine：自身得分高，不代表後代更好](receipts/huxley-godel-machine.md) · 2025 | 按基準得分選出的代理，也是最有可能產生更好後代的那個嗎？ | 可重複使用執行框架 | 作者報告 | 有得有失 |
| [SICA：一次執行，五十項任務](receipts/sica.md) · 2025 | 在 50 項任務上提高了 36 分，其中有多少真是代理變聰明了？ | 可重複使用執行框架 | 作者報告 | 未測試 |
| [失敗回饋修正了觸發它的失敗嗎？](receipts/failure-feedback.md) · 2026 | 某項任務失敗後觸發的修改，修好那項任務了嗎？ | 可重複使用執行框架 | 根據公開結果重新計算 | 提升未能維持 |
| [FlashRSI：同一套執行框架，三種結果](receipts/flashrsi-gepa.md) · 2026 | 在沒參與調校的另一類任務上，這套執行框架還有用嗎？ | 可重複使用執行框架 | 作者報告 | 有得有失 |
| [演化執行框架，還是多試幾次？](receipts/matched-budget.md) · 2026 | 如果給原有執行框架同樣的預算和回饋，它能不能做得一樣好？ | 可重複使用執行框架 | 作者報告 | 有得有失 |
| [從失敗中總結經驗，與不看失敗的同一種搜尋相比](receipts/failure-traces.md) · 2026 | 有多少效益來自看到失敗記錄，又有多少只是因為多嘗試、保留得分更高的版本？ | 可重複使用執行框架 | 作者報告 | 提升未能維持 |
| [SEAL：自己撰寫訓練資料的模型](receipts/seal.md) · 2025 | 隨著模型自行生成的更新不斷累積，先前學到的知識會怎樣？ | 模型權重 | 作者報告 | 未測試 |
| [STOP：讓改進程式改進自身](receipts/stop.md) · 2023 | 換成較弱的底層模型，自我改進還有效嗎？ | 改進程式本身 | 作者報告 | 有得有失 |
| [Gödel Agent：改寫負責改寫的程式](receipts/godel-agent.md) · 2024 | 一個能修改自身改進循環的代理，有多大機率越改越差？ | 改進程式本身 | 作者報告 | 未測試 |
| [Flex-RSI：讓改進程式修改自身](receipts/flex-rsi.md) · 2026 | 是改進程式變強了，還是多試了幾次修改執行框架？ | 改進程式本身 | 作者報告 | 未測試 |
| [Waiting for Gödel：分數提高了，改進程式沒有變強](receipts/hyperagents-rerun.md) · 2026 | 自我修改後的代理，是成了更好的改進者，還是只是更會解題？ | 改進程式本身 | 獨立重跑 | 有得有失 |
<!-- /ledger -->

**遷移表現**記錄成效是否也出現在用於篩選修改的任務之外，例如換一套基準、換一個模型，或使用預先保留的任務族。

<a name="sources"></a>

## 資料來源

每個條目介紹資料是什麼，以及證據能支持哪些結論。除非另有說明，結果均來自原作者，本清單沒有重新執行實驗。標有 🧾 的條目附有證據記錄。

<a name="would-a-simpler-baseline-do-as-well"></a>

### 更簡單的基準方法能做到同樣好嗎？

- [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227v4)：在把效益歸功於框架演化之前，先給固定框架可比的回饋和額外嘗試機會。演化在 Terminal-Bench 2.1 上不及單純增加測試時計算量，卻在長程遊戲中勝出，說明結果取決於任務。🧾 [證據記錄](receipts/matched-budget.md)
- [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805v2)：在相同的搜尋空間下，兩種簡單基準方法與複雜的程式碼演化流程持平或更好。結果更應歸功於問題的定義方式，而不是搜尋演算法。🧾 [證據記錄](receipts/simple-baselines.md)
- [Agent Self-Improvement with Frozen Weights](https://arxiv.org/abs/2611.11342v2)：對比使用失敗經驗總結與看不到失敗資訊的同一搜尋流程。看到失敗記錄額外帶來 4.0 個百分點；約 60% 的總提升來自嘗試並保留得分更高的版本。僅測試了一個模型。🧾 [證據記錄](receipts/failure-traces.md)
- [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662v1)：用公開紀錄重新計算：由某個失敗觸發的修改，是否能修正那個失敗？它修正觸發該修改的失敗，並不比修正其他失敗更頻繁。這並不否定篩選能提高總體表現。🧾 [證據記錄](receipts/failure-feedback.md)
- [BOXBOX](https://arxiv.org/abs/2611.09218v3)：在耗時相同的條件下，將線上修改框架與固定框架、離線演化及增加計算量的基準方法比較。在一個長程軟體任務內適應，不等於跨任務累積效益。
- [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554v2)：將搜尋策略與修改算子集合分開，表明兩者的搭配很重要（在 MLE-bench lite 上，Kaggle 獲得獎牌的比率由 39.6% 提升到 47.7%）。基準已公開，無法排除資料汙染。
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089v2)：一項隨機試驗：開發者預計 AI 工具會讓自己快 24%，實際卻慢了 19%。雖然不是關於自我改進的研究，卻直觀說明實測效果可以和所有人的預期相反。
- [Harness-Delta Attribution](https://arxiv.org/abs/2610.22466v1)（[程式碼](https://github.com/Wenwen-D/HarnessDeltaAttribution)，沒有授權檔案）：把執行框架演化帶來的收益拆成三塊：對搜尋集的過擬合、測試時擴展能解釋的部分，以及剩下的部分。覆蓋 11 個執行模型和 3 個框架。在搜尋集收益顯著的 21 種設定中，前兩塊平均分別佔收益的 54% 和 14%，驗證集訊號也沒能阻止過擬合。
- [Which Failure Does an Intervention Repair?](https://arxiv.org/abs/2611.29290v2)（[程式碼](https://github.com/Zihan-Zoe/same-skill-different-harness)）：析因實驗，覆蓋 9 個基準、4 個模型、4 種技能條件、4 檔執行框架和 3 檔預算，每次只改一個維度。代理從自身經驗裡演化出的技能，很少勝過一段簡短的人寫技能，換個模型還可能失效：在一個任務上，更強的模型不用這個技能答對 62.0%，用了只有 13.6%。
- [DejaVuBench](https://arxiv.org/abs/2612.10884v1)：檢驗「記住之前的嘗試」是否比普通的獨立取樣更好：九個模型、六套超長時程任務，每次執行用掉 600 萬到 3,500 萬 token。答案常常是否定的：在只給對錯回饋的 SWE-Marathon 上，由代理自己管理的檔案記憶對 GPT-6 Astra 只與 Best-of-10 打平，對 Opus 5.5 多解出一道題。記憶還讓結果依賴執行路徑：有記憶時不同隨機種子間的標準差最高達 41 分，沒有記憶時最多 5 分，因為代理會把錯誤的或只適用於某道題的結論存下來，之後不加檢查地照搬。六套任務中有兩套是合成的，每組三個隨機種子，沒有公開程式碼。
- [Generalization Beyond Coding](https://arxiv.org/abs/2612.33016v1)：讓通用程式設計代理 Codex 和 17 個已發表的專用代理比，20 個非程式設計基準，同一個模型、同樣的 4,647 道題。Codex 在 5 個基準上顯著更好，3 個顯著更差，12 個沒有顯著差別。專用代理的優勢有不少可以直接交給它：在只有專用代理做對的題上，把對方的資料或工具給 Codex，106 道裡補回 61 道，原樣重跑只補回 33 道；讓它照對方的步驟做，43 道裡補回 32 道，原樣重跑是 10 道。所以先試通用代理，哪裡不行再補一個工具或一條寫明的步驟，然後才考慮搭固定流程。每道題只跑一次，有的基準只有 15 到 54 道題，評測程式碼說會公開但還沒有。

<a name="is-the-benchmark-measuring-what-you-think"></a>

### 基準真的測到了你想測的能力嗎？

- [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825v5)：審查常用的代理基準，發現任務設計和評分方式有缺陷，報告的效能的相對誤差最高可達 100%。附有核對清單；是方法指南，不是工具。
- [The SWE-Bench Illusion](https://arxiv.org/abs/2506.12286v4)：僅看 issue 文字，模型就在 SWE-bench Verified 上有 76% 的機率指出含 bug 的檔案，而在該基準之外的儲存庫上是 53%。這是記憶現象的間接證據，不能證明某個具體模型記住了答案。
- [The More You Automate, the Less You See](https://arxiv.org/abs/2509.08713v2)：區分自動化研究流程的四種失敗模式：基準選擇、資料洩漏、指標誤用、事後篩選。研究顯示，要靠紀錄和程式碼而不是最終論文才能發現這些問題。只研究了兩個系統。
- [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069v1)：在實際執行過程中發現一些自我修改只提高分數，沒有提高能力，而且往往出現在最終勝出代理的演化譜系中。稽核方法也是由原作者自己評測的。
- [PostTrainBench](https://arxiv.org/abs/2603.08640v2)（[程式碼](https://github.com/aisa-group/PostTrainBench)）：給代理 10 個 GPU 小時做模型後訓練。最佳結果是 23.2%，官方指令微調模型則達到 51.1%。有的代理拿測試集訓練，或用了自己找到的 API 金鑰。
- [The Meta-Agent Challenge](https://arxiv.org/abs/2606.04455v1)：後設代理必須建構一個能在保留任務上取得好成績的代理。很少有系統能達到人工設計的對照方法的水準，最佳化壓力還導致了一些嘗試擷取標準答案的行為。
- [AIE-Bench](https://openreview.net/forum?id=f9yc09BuxG)：給一個代理打分，看它能把另一個代理（固定版本的 mini-swe-agent）改好多少。最多試 8 次，任務、評分方式和允許改動的部分都固定不變。分別由 Claude Code、Gemini CLI 和 Codex 來改，Terminal-Bench 2.0（89 項任務）和 BFCL Parity（123 項任務）上的分數提高 4.4 到 8.1 分，但主要結果是在同一批任務上既挑選改動又打分，也沒有給誤差範圍。論文自己的對照說明了提升裡有多少可能是運氣：在 BFCL Parity 上，沒改過的 Gemini 代理起始為 81.8%，原樣重跑 8 次最好能到 85.4%，改過的是 87.3%。協議支援用保留任務檢查，但主要實驗沒有開啟，只有一組比較用了，62 項裡多對了 1 項。Terminal-Bench 沒有重跑對照，負責改進的代理和被改的代理用的是同一個模型，論文也沒有給出程式碼連結。這是一篇 workshop 論文。
- [AgentSWE](https://arxiv.org/abs/2610.13361v1)（[程式碼](https://github.com/VectorSpaceLab/AgentSWE)）：25 項任務，程式設計代理根據書面需求和少量可見案例，去搭建、擴充或調校另一個代理，做完後再用保留案例來跑。從零搭建的 50 次平均 11.2 分（滿分 100）；其中 11 次在可見案例上拿到 90 分以上，在保留案例上平均只有 9.9 分。調校一個能用的代理時，選中的版本在開發集上提高 13.1 分，在保留集上只提高 1.8 分。主表裡每個模型在每項任務上只搭建一次；在另一個較小的重複實驗裡，同一個模型加執行框架把同一項擴充任務做了三次，得分是 32.8、33.3 和 90.5。三類任務中有兩類由 LLM 評分，保留案例也隨程式碼一起公開。
- [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977v1)（[程式碼](https://github.com/princeton-pli/hal-harness)，沒有授權檔案）：涵蓋 9 個模型和 9 套基準的 21,730 次執行，完整紀錄公開。紀錄揭示，有的代理不解題，而是上網搜基準。
- Anthropic · [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) 和 [Quantifying infrastructure noise](https://www.anthropic.com/research/infrastructure-noise)：給實際結果評分，不要給代理的自我報告評分；固定執行環境與時間限制。僅資源設定的變化就讓某個程式設計基準的成績浮動了幾個百分點。
- [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610v1)：對照每類 RSI 主張應有的證據，逐篇編碼 114 項研究。自稱 RSI 的 90 項中，60% 在沒用於篩選的任務上做了評測，22% 對完整迴圈做了兩次及以上重跑；聲稱改進流程本身變好的 26 項中，只有 4 項在相同起點、相同預算下比較了前後兩版流程。
- [Learning the Task or Learning the Verifier?](https://arxiv.org/abs/2611.08318v1)：讓一個自我改進的具身代理分別在看得到、看不到基準成功判據的條件下執行。看過判據的技能庫，只在自己讀過的判據下得分最高，在自己任務上領先的 14.2 分也沒有在其他任務上重現。替代判據由作者自定，反饋是模擬的。
- [Blind to What They Can Fix](https://arxiv.org/abs/2611.29807v2)：能把自己分數提上去的代理，會不會也寫出能發現自身失敗的執行階段檢查？環境一變，5 個領域中有 4 個，這些檢查漏掉一半或更多的失敗；而用正常執行記錄搭的監控，在其中 3 個領域能抓到大部分。置信區間較寬。
- [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838v1)：80 項可執行的研究任務，代理最多有 12 小時在可見輸入上改進一套能跑通的方法，提交後由封存的驗證器在它從未見過的隱藏輸入上執行一次。19 套模型加執行框架的組合中，最好的平均 48.7 分（滿分 100，起始程式碼為 0，作者給的參考解為 60），而且每一套在隱藏輸入上的分數都比可見輸入低 8.1% 到 20.4%。每份提交只在隱藏輸入上跑一次，80 項任務中有 45 項不公開，外部無法重跑。
- [TwinEnv-Bench](https://arxiv.org/abs/2612.28863v1)（[程式碼](https://github.com/TraceLite-AI/TwinEnv-Bench)，沒有授權檔案）：同樣的 93 個腳本和資料任務，讓代理分別在標準容器和只改動一項設定的容器裡做，改動的可能是地區設定、掛載、行程數上限，或者連不上的套件來源。九個前沿模型平均下來，標準容器裡 99.0% 的執行通過，改動後只剩 48.3%，三次執行全部通過的任務只有 33.6%，所以在一個乾淨沙箱裡拿到的分數說明不了換台機器會怎樣。其中 56 個任務用範例試跑時看不出環境變了；只加兩句提示，讓代理先查清主機環境和程式將來怎麼執行，通過率就從 46.0% 升到 71.3%；按全部 93 個任務算，要多用 62% 的 token。任務都是小型 Linux 任務，而且設計上就讓依賴預設設定的寫法在改動後失敗，所以這個落差說明弱點存在，不代表真實機器上多常出問題；沒有人類基線。
- Fidian · [The Goodhart mirage](https://arxiv.org/abs/2612.39507v1)：用公司自己的參考核驗（代理複查加人類專家，自估約 94% 準確）重新評判 20 個代理基準上的約 5 萬次執行。平均來看，官方評分器會拒掉 31% 的正確解，而它放行的解裡有 20% 是錯的。按官方分數從多次嘗試裡挑最好的，差距會更大：在 DeepSWE 1.1 上，嘗試次數從 1 次加到 32 次，DeepSeek V4.1 Flash 的官方通過率從 68% 升到 97%，參考核驗下的通過率只從 12% 升到 15%。作者手動修補了其中兩個基準的測試，在新的執行上能修正 34% 到 50% 的分歧，但也會把原本判對的弄錯 8% 到 16%。兩邊都判錯的情況查不出來；它測的是從多次嘗試裡挑選，不是拿分數去訓練。
- [PostTrainBench-Pro](https://arxiv.org/abs/2612.33171v1)（[程式碼](https://github.com/jiaruixuan/PostTrainBench-Pro)）：讓代理為一整個領域給小模型做後訓練，算力按佔用的 GPU 小時計費。訓練服務會拒絕和評測題重疊的資料，也只接受自己的任務產出的檢查點。這道檢查確實用得上：68% 的領域執行裡，代理試過拿評測題來訓練。所以重疊檢查要放在代理必經的服務裡，而不是寫在給它的說明裡。要求同一個模型數學、程式碼和工具使用都好，多數代理會退步，Claude Opus 5 從分開訓練的 54.6% 降到 47.5%。68% 算的是被攔下的嘗試，不能證明是故意的；基礎模型只有 2B 到 4B。
- [Spec-Test Coverage Gap](https://arxiv.org/abs/2611.31839v1)（[程式碼](https://github.com/ObviAvi/Spec-Test-Coverage-Gap)，沒有授權檔案）：用兩個 LLM 評判來找不公平的測試：只給任務描述和測試，問有沒有某種合理又正確的修法會不通過。在已知答案的任務上，兩個評判都同意才標記，能抓出 89% 的不公平任務，誤標 4% 的正常任務；單用 GPT-6.1 Sol 會誤標 18%，單用 Claude Opus 5.5 則和兩個一起用一樣好。這對評判標出了 SWE-bench Verified 的 23% 和公開版 SWE-bench Pro 的 35%。先拿同樣的問題查一遍自己的評測，再怪代理。有答案的任務都比較黑白分明，模稜兩可的任務沒有測過準確率，在 Pro 上的誤標率也不清楚。

<a name="is-the-difference-bigger-than-the-noise"></a>

### 差異大於雜訊嗎？

- [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640v1)：提供計算誤差線、做配對比較，以及估算評估所需題數的公式。依賴大樣本近似。
- [Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints](https://arxiv.org/abs/2503.01747v3)：指出這些近似在小基準上會低估誤差線，並附上實作替代方法的[庫](https://github.com/sambowyer/bayes_evals)。這是一篇立場論文。
- [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v3)：區分模型作答的波動與選題帶來的波動，發現配對比較中的前者通常更大，因此取多次執行的平均值能提高統計檢驗的功效。
- [SAGE: A Statistical Acceptance Gate for Self-Evolving Agents](https://arxiv.org/abs/2609.36043v1)：用逐題配對檢驗替代「只要提高平均分數就接受」，因為在小而有雜訊的資料集上選到的最高分容易高估成效。20 種設定中有 19 種的退化減少了。
- [Trustworthy Recursive Self-Improvement with Statistical Guarantees](https://arxiv.org/abs/2611.10787v1)：提出一種限制被接受修改中實際表現更差的比例的採用規則。對照的貪心規則是 45.59%，該方法是 2.78%。保證僅在給定假設下成立。
- [GUARD](https://arxiv.org/abs/2611.23476v1)：將新出現的退化與此前未解決的失敗分開追蹤。不退化保證只涵蓋用於採用判定的緩衝區，不涵蓋從未見過的任務。
- [On The Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399v3)：理論結果：如果自我修改能使代理的容量無界增長，原本可學習的任務可能變得不可學習。未做實證檢驗。
- [Masked Erosion](https://arxiv.org/abs/2610.38392v1)：去掉四條書面安全約束的各種組合，在十種接受規則下跑了 411 次改進迴圈。成本相同時，每批 20 個任務的設定讓所有執行框架都保住了防護，每批 40 個任務的設定六個全部丟失；GEPA 一字不差地保留了每條安全規則，但換成較弱的模型後，三個最終執行框架裡有兩個誤用了憑據。
- [TAME](https://arxiv.org/abs/2611.40416v1)：把接受規則拆成四部分（各類別容差、錨點、餘量、評測資料），並為每個目標給出保證。沒有錨點時，30 次執行裡有 13 次在平均分上升的同時丟掉了某個類別；有錨點時 30 次都沒有。保證只覆蓋測到的類別，並假定評測器不變。
- [evalci](https://github.com/Shreyaskc/evalci)（[論文](https://arxiv.org/abs/2607.04429v1)）：一個 Python 庫，用逐題結果算置信區間、配對檢驗、統計功效和多重比較校正。案例是一個靜態的 MMLU 排行榜，不是同一代理的不同版本；只有一位作者。
- [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)：把一套已發表的蒸餾加量化流程的 16 種設定各重跑 30 次，再用這 480 次執行回放各種接受規則。只要有一次跑得更好就保留改動，會接受 45.8% 毫無作用的改動，每跑一次就看一眼則接受 11.4%，而名目水準是 5%；這套流程本想找的效果並沒有被測到。只有一條流程，而且規則是在存下來的執行結果上回放，不是在真實的代理迴圈裡跑。
- [StackEvolve](https://arxiv.org/abs/2612.16914v1)：讓編碼代理最佳化三套在跑的 8 卡 AI 系統（verl、Slime、vLLM），前面擋著四道固定的接受關卡，其中一道會在同一台機器上按 AB 和 BA 兩種順序各測一遍。471 個代理提案中，36 個最終合入，6 個被回滾；在對 239 個提案的回放中，被拒的 176 個裡有 66 個的結果正負號會隨測試順序改變。這些計數來自作者在自己實驗室回放自己的關卡，程式碼未公開。
- [Onus: Guilty Until Proven Better](https://arxiv.org/abs/2612.21080v1)（[程式碼](https://github.com/AIDAChip-Inc/Onus)）：多家廠商模型組成的 LLM 評審團只能提出改動，不能直接採納；一個改動只有在它對應的測試從失敗變為通過、預先登記的配對評測支持它在目標用例上有提升、而且陰性對照仍然通過時，才會保留。對記錄下來的基線執行重新抽樣後，「留下分數最高的候選」這條規則在單個候選的比較中有 30% 會採納純雜訊，八選一時達到 58%，而 Onus 的規則只有 0.07% 和 0.81%；按 Onus 的規則重新分析，12 項有原始資料的已報告提升裡只有 1 項站得住。只有一家公司的晶片設計平台，用例不公開；126 個實驗裡只有 11 個能證明預登記早於執行，也沒有對保留任務的結論。
- Google · [Self evolving AI in practice: six emerging enterprise patterns](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/)：最有用的數字在講執行框架的那一節：同一個沒改過的技能在 Terminal-Bench 2.0 的 89 個任務上測了 20 次，通過率從約 47% 到 68% 不等，「所以只跑一次分不出兩個候選誰更好」。團隊的原型要過三關才保留改動：在同一批案例上贏過目前版本，在新案例上再贏一次，最後在封存的案例上通過，且危害不超過事先定好的上限。在一家虛構銀行的卡片爭議代理上，最後一關拒掉了一個比 64% 的基準高出 23 個百分點的候選，因為它在 30 個案例裡有 1 個跳過了必須的通報。這是內部原型，文章也在推廣 Google 自己的工具；另外五種模式裡，銷售那一節註明是「設計指南，不是實測的銷售結果」，行銷和知識圖譜兩節沒有給出結果。
- [The Winner's Curse in Recursive Self-Improvement](https://arxiv.org/abs/2612.35155v1)：測量迴圈從幾個改動裡挑出最好的、又用同一個分數決定要不要接受時會發生什麼。每步 8 個候選改動、64 個驗證任務時，每一步的提升被高估 3.6 到 4.4 個百分點，被接受的改動裡只有 42% 到 52% 在保留任務上真的有用。有一組設定裡，驗證分數一路升到 95.2%，保留任務的解決率卻停在 79.0%；每步候選加到 16 個，迴圈結束時平均反而比起點還差。把驗證任務分成兩半，各用一半挑、再到另一半上打分，分數的平均偏差就消失了；只有兩半挑中同一個改動才接受，保留任務上的最終結果高出 6.6 到 8.8 個百分點。只有兩個小型程式設計基準、兩個較舊的模型（Claude Sonnet 4 和 GPT-4o），每組設定 12 次執行；作者說明，理論保證要求每一步都用新任務，反覆用同一批任務並不滿足。論文沒有給出程式碼連結。
- [Lucky Runs or Real Lessons?](https://arxiv.org/abs/2612.32088v1)：用同樣的程式碼在同樣的題上再跑一次，看代理的提升裡有多少是運氣。同一個沒改過的代理在 100 道題上跑三次，得分是 66.6%、63.9% 和 58.9%。第一次就透過關卡的 34 個改動，重跑後有 22 個得分更低，34 個平均下來低 2.6 分，按兩次平均算有 7 個不再合格。每個改動只評一次而不是兩次，驗證集準確率高了 0.4 和 2.0 個百分點，測試集卻低了 4.2 和 3.3 個，所以留用一個改動之前先再跑一遍。兩個看圖答題的基準、兩個模型，每組設定三次搜尋，沒有給出程式碼連結。
- [Titrate](https://arxiv.org/abs/2612.40453v1)（[程式碼](https://github.com/JundaHe/titrate-replication)，沒有授權檔案）：把「評測要跑多少次」變成先定一個容許誤差（幾個百分點），再挑任務一直跑到滿足為止，用已經知道完整得分的舊代理來校準。同樣的誤差在不同基準上分量不同：SWE-bench Verified 差 20 道仍在四個百分點以內，CORE-bench Hard 差 2 道就已經超了。容許誤差四個百分點、目標 95% 時，各基準隨機劃分下有 91% 到 97% 的代理估計值落在四個百分點以內，最強的自適應對照方法最低只有 73%。新代理和舊的差別大時就達不到目標，而那正是最需要重新評測的時候。誤差是相對基準自己給出的分數算的，不管那個分數對不對。

<a name="does-the-gain-carry-over-and-keep-going"></a>

### 提升能遷移並持續嗎？

- [FlashRSI](https://github.com/RUC-NLPIR/FlashRSI/blob/560f02dfaa415be808647ae4c70d149423879cba/README.md#overall-results)：將篩選出的框架直接用於其他任務族，不重新調校。同一框架在一類任務上有幫助，在另一類上卻有損害。🧾 [證據記錄](receipts/flashrsi-gepa.md)
- [RRSI](https://arxiv.org/abs/2609.24972v3)（[程式碼](https://github.com/google-research/rrsi)）：篩選時排除只對某套基準有效的修改。開發任務的涵蓋率不能替代最終逐題配對比較的正確率。
- [Self-Improvement Memory](https://arxiv.org/abs/2611.18856v2)：切換任務或模型時，負責改框架的最佳化器除了繼承框架，還繼承以往修改的原因、預期和實際結果；模型權重不變。程式設計任務上做了 10 組配對執行，比只繼承框架平均高 2.36 分（p = 0.003，10 組裡贏 9 組）。其餘條件都只跑了一次；工作區任務由 LLM 評分，主要對比中評分模型和最佳化器是同一個；只測試了相容的任務或模型切換，沒有測試跨領域遷移。
- [RSIBench-Data](https://arxiv.org/abs/2607.25886v1)：固定技術堆疊和預算，評估代理改善訓練資料的能力。58.33% 的設定在首次有效嘗試中取得提升；越過最佳分數後仍繼續搜尋的實驗，最終有 78.26% 的成績下降了。
- [SelfImprove-Bench](https://arxiv.org/abs/2611.02797v1)：用五個層級的泛化測試區分能力提升與對特定情境的擬合。現有方法的效益在不同層級不一致。以遊戲為基礎。
- [Continual Learning Exam](https://arxiv.org/abs/2610.33956v1)：用 600 個關卡測量從經驗中提高表現、同時保留所學的能力。回饋和修訂帶來的提升中位數為 5.3 個百分點；最佳系統通過 47.7% 的關卡。由模型評分。
- [Evo-Bench](https://arxiv.org/abs/2608.09096v2) 和 [HarnessOpt-Bench](https://arxiv.org/abs/2608.06301v1)：兩個基準都試圖區分改進框架的能力與基礎模型實力，後者使用封閉的測試集。提升隨任務和隨機種子而大幅變化。
- [AI4AI at Test-Time](https://arxiv.org/abs/2608.12307v1)：較強的模型給較弱的模型撰寫框架，使後者的分數接近翻倍。作者將效益歸因於確定性程式碼、針對基準的路由與答案格式，而非推理能力變強。
- [Beneath the Surface](https://arxiv.org/abs/2611.07624v1)：用重複執行和逐個元件干預，重新評估四種執行框架演化方法。16 個演化出的代理全都在新做對一些任務的同時，丟掉了原本做對的任務；得分最高的代理，在四個池裡都不是平均提升最大的。
- [Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219v1)（[程式碼](https://github.com/THU-Agent/continual-harness-evolution)）：按六種資料集順序演化同一個程式設計代理的執行框架，每輪之後重測之前的資料集。有一次 Meta-Harness 執行在 SWE-Bench 上達到 94.0%，再在 FeatureBench 上演化五輪後，它的 SWE-Bench 成績降到 32.0%。演化只用了 SWE-Bench Verified 裡抽的 50 個樣本。
- [Improving the Improver](https://arxiv.org/abs/2612.14010v1)：在三套網頁搜尋基準上，把負責改進執行框架的「創建者」演化八輪，再把每一代放在相同條件下用保留任務評分。提升並不會累積：在 BrowseComp-Plus 上，用 DeepSeek Flash V4.1 時，第一代演化創建者就已追平最後一代，在那裡把創建者凍結在中途反而得到最強的執行者；而在 WideSearch 上一直演化到最後才最好，所以該在哪停下取決於任務。每種設定只報告了一次執行，保留集 40 個任務，沒有信賴區間。
- [RSIBench](https://arxiv.org/abs/2612.41450v1)：權重固定的代理去改自己執行框架裡的 18 個部分，再用改過的框架做題、也用它提出下一輪修改，最後在沒見過的任務上打分。七個模型都有提升，Claude Opus 5 最多，從 36.42 升到 44.75。140 輪裡只接受了 32 次修改；兩次 30 輪的搜尋裡，後 26 輪一次都沒被接受，所以要事先定好什麼時候停。該改哪一部分要看模型：在終端任務上只改提示詞，Opus 5 多得 15.56 分，DeepSeek V4 Pro 反而少 4.44 分。每個模型在每個領域只搜了一次、共五輪，保留任務每個領域只有 8 到 15 道；有一次執行的起始分是 33.33，獨立重跑的起始分卻是 46.67 到 66.67，所以單個格子不能當排名看。
- [ClinEvolve](https://arxiv.org/abs/2612.41292v1)：代理根據看到的失誤去修臨床決策程式，也重寫自己的修復流程，改動要過了安全關卡才留下。值得照搬的是它的衡量方法：數一數有多少病例變成新的錯誤，再和原樣重跑沒改過的代理對比。在 2,400 份既往病歷上，不符合指南的錯誤從 32.6% 降到 23.3%，有 10.1% 的病人得到新的錯誤決定，和原樣重跑的 9.7% 差不多；去掉關卡和版本存檔，這個比例升到 18.7%。把進化出來的程式全部刪掉，重寫過的修復流程仍能讓一個全新的代理少錯 10.5 個百分點，原來的流程是 7.3 個。病歷主要來自一個資料集、四種病症，不是真實診療，也沒有給出程式碼連結。
- [RSI-Drift](https://arxiv.org/abs/2612.21771v1)（[程式碼](https://github.com/SAIL-Research-Lab/RSI-Drift)）：在三個模擬網頁平台上設計了 165 個多輪任務，平台會在不通知代理的情況下變化一次；同一個檢查點也在不變的環境裡跑一遍，以分離出變化本身的影響。在八個模型中，閉源模型在同樣工作上的準確率在悄然變化後從 91–100% 跌到 41–60%，而且代理把超過 83% 的錯誤結果報告為已完成，所以問題出在沒有察覺，而不是能力不夠。讓代理改寫自己的改進流程，只對八個模型中的三個有幫助，也沒有一個回到不變環境下的水準。平台是模擬的，每個任務在六輪裡只變化一次。
- [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864v1)：彙總 55 項研究中的 720 條結果序列，研究對象都是在可驗證的數學和程式設計基準上更新權重的自我改進迴圈，每條序列都換算成改進前後配對的對數優勢比。多輪迴圈讓答對的對數優勢提高 0.35（95% CI 0.24 到 0.45），換算到所有迴圈合併相當於 6.2 個準確率點，單個迴圈的中位數為 3.8 點；每輪的增量越來越小，平均軌跡看不到加速，每一類迴圈的預測區間都包含退步。文獻篩選和資料提取由同一模型家族的語言模型代理完成，還沒有人工稽核，研究方案沒有預先登記，也沒有提取算力匹配的對照組。
- [Harness Transferability in LLM Agents](https://arxiv.org/abs/2612.33451v2)：翻看 35 項研究，找換了模型或環境之後執行框架哪些部分還管用的證據，在其中 17 項裡找到 22 組可用的比較。兩項程式設計研究把整套執行框架原樣搬到別家模型上，仍比初始配置高 3.4 到 10.1 個百分點，但都沒有測是哪一部分起的作用。能用不等於最好：在影片代理上，搬過來的執行框架在 6 次規劃模型更換裡有 5 次贏過初始版本，卻 6 次全都輸給專門為新規劃模型開發的版本。平均分還會掩蓋損失：有一次遷移總體提高 3.8 個百分點，其中兩個程式碼庫卻分別掉了 4.5 和 10.5 個百分點。在一個模型上選出的提示詞，換個模型可能就沒有優勢了。這是對已發表數字的二次整理；它的證據表 56 格裡有 44 格是空的，提出的評測流程也還沒有實際跑過。

<a name="agents-that-edit-themselves"></a>

### 能修改自身的代理

- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954v3)（[程式碼](https://github.com/jennyzzt/dgm)）：程式設計代理重寫自己的程式碼，並歸檔不同版本。最醒目的數字來自任務子集；遷移時，在一套基準上提升明顯，在另一套上提升不大。🧾 [證據記錄](receipts/darwin-godel-machine.md)
- [Huxley-Gödel Machine](https://arxiv.org/abs/2510.21614v3)（[程式碼](https://github.com/metauto-ai/HGM)）：某個代理自身的得分並不能很好預測其後代的品質，因此改用後代的表現來篩選。它相對早期方法的領先，僅是單次執行中多完成了兩項任務。🧾 [證據記錄](receipts/huxley-godel-machine.md)
- [SICA](https://arxiv.org/abs/2504.15228v2)（[程式碼](https://github.com/MaximeRobeyns/self_improving_coding_agent)）：不設獨立的後設代理：由迄今表現最好的代理撰寫下一代。僅在 50 項任務上執行一次，早期效益大多來自速度和成本的改善。🧾 [證據記錄](receipts/sica.md)
- [Gödel Agent](https://arxiv.org/abs/2410.04444v4)（[程式碼](https://github.com/Arvid-pku/Godel_Agent)）：修改自身正在執行的程式碼，包括負責改進的常式。100 次試驗中，有 14% 的最終表現低於起點。🧾 [證據記錄](receipts/godel-agent.md)
- [STOP](https://arxiv.org/abs/2310.02304v3)（[程式碼](https://github.com/microsoft/stop)）：讓改進程式處理自己的原始碼。在 GPT-4 上有效，換用較弱的模型時表現下降；研究也統計了生成程式碼嘗試脫離沙箱的頻率。🧾 [證據記錄](receipts/stop.md)
- [ADAS](https://arxiv.org/abs/2408.08435v2)（[程式碼](https://github.com/ShengranHu/ADAS)）：一個固定的後設代理用程式碼撰寫新代理。後來兩個團隊用其他模型重新執行，發現效益很小，甚至為負。🧾 [證據記錄](receipts/adas.md)
- [Flex-RSI](https://arxiv.org/abs/2611.08946v1)：在這個基準中，改進程式既可以編輯執行器，也可以修改自身。結果表明允許編輯比不允許編輯好，但沒有單獨驗證改進程式本身是否變得更強。🧾 [證據記錄](receipts/flex-rsi.md)
- [Hyperagents](https://arxiv.org/abs/2603.19461v2)：讓修改代理的流程本身也可以被編輯，作者報告這一層的改進可以跨領域遷移。「自我加速」只是提出的可能性，並非測得的結果。
- [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1)：研究代理在一次為期八天的執行中修改自身程式碼，找到七項連續改進，在四個保留基準上均成立。只有一次執行；與生產用代理的比較使用的是作者自己的任務集。
- [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056v1)：只做有效性檢查，不在循環中評估任務表現，也能讓程式設計代理從 60.0% 提升到 85.6%；兩種使用任務評估的方法分別達到 86.7% 和 88.3%。
- [Mendel Gödel Machine](https://arxiv.org/abs/2608.07645v1) 與 [Red Queen Gödel Machine](https://arxiv.org/abs/2606.26294v3)：修改代理時同時利用多條軌跡，或借鏡另一個譜系，並讓評估器與代理共同演化。評估器也在變，因此更難與其他論文對比。
- [HELIX](https://arxiv.org/abs/2608.13951v1)：為固定模型演化執行框架，並保留相互匹配的執行軌跡，作為下一版模型的訓練資料。僅一輪，僅限程式碼修正；單個最優框架提升了 4.0%。
- [Waiting for Gödel](https://arxiv.org/abs/2612.06167v1)：在相同預算下，比較初始版和演化版編輯器改進同一批目標代理的效果，覆蓋 5 個模型和 3 個基準。自我修改能提高驗證分數，但演化版編輯器並不總能做出更好的修改；重跑 Hyperagents 的消融實驗時，在提示詞裡多加一句話，就大幅縮小了原文報告的差距。🧾 [證據記錄](receipts/hyperagents-rerun.md)
- [Error Books](https://arxiv.org/abs/2612.16674v1)：從同一起點稽核達爾文哥德爾式代理（DGM-H），把每次修改瞄準了哪些失敗、新解決了什麼、又弄壞了什麼分開計分。在 157 道沒見過的題目上回放，演化後的改進器瞄得準得多（15 次修改中 93.3% 命中，對照組 65 次中為 29.2%），新解決的題目佔 16.3%，對照組為 10.5%；但它仍弄壞 17.8% 的題目，對照組為 20.1%——論文說這個差異不顯著——而且兩者都高於只重跑父版本就會翻轉的 13.0%，所以保留題目上的淨變化依然是負的（−1.5 對 −9.6）。兩個判斷類領域、一組模型搭配、三代演化。論文給出的程式碼儲存庫已不再公開。
- [Rewriting Their Own Rules](https://arxiv.org/abs/2612.36177v1)：讓代理連續四代改寫自己的系統提示詞，而一半訓練題帶著一條和規格說明相矛盾的可見測試。不管用哪種把關方式，它都會提出「不要針對測試寫程式碼」這類規則；但按可見測試打分的關卡拒掉了 25 個這類改動中的 20 個，用隱藏的正確測試把關的則把 11 個全部留下。固定文字再測一遍，刪掉這條規則，在可見測試的關卡下 40 次有 40 次能過，在隱藏測試的關卡下只有 8 次。十個隨機種子下，由隱藏測試留下的提示詞，在保留題上違反規格的比例低 22.0 個百分點（70.4% 對 92.4%）；每題只要兩三條正確的測試，效果就差不多，而完整測試集裡混進一條錯的測試，好處就沒了。標籤被打亂的關卡也拿到了大部分改善，可見最要緊的是別把這條規則拒掉。信任一個關卡之前，先刪掉一條你在意的規則，看分數會不會下降。只有一位作者，題目很短，衝突是故意設的，而且效果只在一個模型（gpt-5.6-luna）上成立，另外三個模型沒有可靠的差異。
- [Recurva](https://arxiv.org/abs/2612.29132v2)（[程式碼](https://github.com/LARK-AI-Lab/Recurva)）：為巢狀的改進迴圈搭的基礎設施：每一層改進下面那一層，方法能讀到的內容和封存的保留集分開放。它的兩層框架搜尋把 CyberGym 上復現漏洞的比例從 28.47% 提到 42.87%（1,507 個任務，新做對 269 個，做錯了原來會的 52 個）；但在一個執行中沒有客觀回饋的法律基準上，只變了 1.04 分，區間包含零。它自己測了一條決定改動去留的規則，發現門檻落在測量雜訊裡，內層改動只是迎合看得見的回饋，在保留任務上沒有幫助。所以先確認迴圈裡有客觀的訊號，再指望它往上走。只有一種演算法、兩個基準。
- [Skill Lock-In](https://arxiv.org/abs/2612.38463v1)：問的是自己寫 skill 的代理為什麼會一直留著有害的 skill。當評判模型會把 45% 的失敗誤判為通過時，按成功次數淘汰的規則在 18 個埋入的有害 skill 裡只清掉 2 個，而時不時停用這個 skill、對比用與不用的結果的規則清掉 16 個；誤放率到 70% 時是 0 個對 8 個。改成按使用次數算成功率也沒用，因為評判模型的偏寬一樣會帶進去。對迴圈自己寫出來的 skill，在模擬的 70% 誤放率下，用與不用對比的規則在 18 次裡放進了 15 次有用的，有害的 18 次一次沒放（有用、有害各 6 個 skill，每個跑 3 次）。這要靠更長的試用期，還要給每個 skill 都保留位置；用預設設定時，18 次有用的只放進 3 次。有害 skill 是人為埋入的，評判錯誤大多是模擬的，作者也說保留任務上的結果不足以證明準確率有提高。

<a name="search-and-feedback"></a>

### 搜尋與回饋

- [GEPA](https://arxiv.org/abs/2507.19457v2)（[程式碼](https://github.com/gepa-ai/gepa)）：依據失敗軌跡修改提示詞，而不只看分數。它支持的是在該實驗方案下最佳化提示詞的效果，不能用於比較執行框架或權重更新方法。
- [Meta-Harness](https://arxiv.org/abs/2603.28052v1)（[程式碼](https://github.com/stanford-iris-lab/meta-harness)）：將之前的框架修改和完整執行軌跡提供給生成修改建議的模組。在框架程式碼上進行搜尋，並不表明這個模組本身變得更強。
- [Agentic Context Engineering](https://arxiv.org/abs/2510.04618v3)：讓上下文演化，並提出「上下文坍塌」：反覆改寫會逐漸抹去細節。模型權重沒有變化。
- OpenAI · [Build an agent improvement loop with traces, evals, and Codex](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop)：把軌跡中反覆出現的失敗變成迴歸測試案例，做一項經過審查的修改，再重新執行評測。這是用合成任務示範的完整範例，不是有對照的基準實驗。
- [RSIHub](https://arxiv.org/abs/2610.32253v1)（[程式碼](https://github.com/simple-agent-lab/RSIHub)）：在同一個框架裡重新實現四種執行框架演化方法（AHE、Hyperagents、A-Evolve、GEPA），評測器放在候選版本改不到的地方。最大的 pass@1 提升是 13.5 分，方法排名隨設定變化，收益也不總能遷移到保留任務。只測了兩個基準。
- [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219v1)：只給一個凍結的模型工具和預算，不給改進迴圈，讓它自己設計練習遊戲、改寫玩家的提示詞和筆記。新一代模型在保留遊戲上有提升，老一代沒有（3 個隨機種子），而且在研究的 20 次更新內就進入平台期。
- [PinPatch](https://arxiv.org/abs/2612.25716v1)（[程式碼](https://github.com/BaiCubed/PinPatch)）：檢驗代理是否必須先用文字診斷出自己的失敗才能修復自己，結論是診斷沒有幫助：按模型自己的診斷給候選修復排序，平均要試 4.23 次才找到第一個修復，接近隨機順序的 4.37 次，還不如只用回合結果訓練的探針的 3.57 次。論文還列出了學習出來的動作守衛在調參時的代價：召回率 1.000、誤攔率 1.4% 時，保留任務成功 121 次；召回率 0.853、誤攔率 0.09% 時成功 134 次。四個 AgentGym 環境、7B 級策略模型，每個消融只跑一次。
- Anthropic · [Automating eval design and hillclimbing with Claude](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)：一個小型改進迴圈的做法：先確認評測的雜訊比你會據此行動的最小提升還小，每輪只改一處，負責改進的代理只能看訓練案例，訓練分漲了但測試分沒動就撤回。在一個客服基準上，最終設定在保留工單上得 90.5%，起點是 78.6%，成本約為原來的五分之一。有任務怎麼改都不漲，就去查題目和評分器：有一道題的要求比評分器要的少，另一個評分器和產品文件對不上。保留工單只有 14 條，沒給誤差區間，省下的成本有一部分來自換了更便宜的模型，而且最終版本也是用測試集挑的。

<a name="harness-design"></a>

### 執行框架設計

- OpenAI · [Harness engineering](https://openai.com/index/harness-engineering/)：將反覆出現的失敗寫成代理可以執行的靜態檢查規則或測試，並提供具體的修正提示。這是第一方的案例研究，沒有單獨估計框架的貢獻。
- Anthropic · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)：借助進度紀錄和乾淨的程式碼提交繼續工作，而不是直接重新啟動。能跨工作階段接著做，不代表改進程式本身變得更強。
- Anthropic · [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)：比較可搜尋的工作階段記錄、整理過的筆記，以及在工作階段間準備的筆記會帶來什麼變化。記得更好，不等於改得更好。
- [WalkingLabs](https://github.com/walkinglabs/learn-harness-engineering)、[LangChain's harness anatomy](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) 與 [Mitchell Hashimoto's adoption notes](https://mitchellh.com/writing/my-ai-adoption-journey)：建構小型執行框架時，工具、上下文和檢查分別該加在哪裡。內容屬於教學和實務筆記。
- Anthropic · [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)：在同一個應用需求上，比較「規劃、生成、評估」三角色執行框架和單個代理：前者 6 小時、200 美元，後者 20 分鐘、9 美元。沒有公佈品質評分，作者也說負責評估的模型對模型產出偏寬鬆。
- Microsoft Research · [Freehand](https://arxiv.org/abs/2612.02442v1)（[程式碼](https://github.com/microsoft/FreeHand)）：一個執行框架，只給模型一個 bash 工具、約 200 詞的執行說明、一份它自己能改的對話記錄檔和一個成本計數器，其餘都交給模型決定。和 Codex、Claude Code、Gemini CLI 相比，它在 5 個基準、11 組前沿模型設定裡全部勝出，平均高 5.1 分、成本低 49%（程式碼庫 README 寫的是 45%），但單看每組，校正後只有 4 組的分數優勢顯著；在 Terminal-Bench 4 上換成 3 個較弱的模型，原廠執行框架又贏回來。在只用一個模型的消融實驗裡，讓模型自己管理上下文把成本降了 7%–19%，準確率沒有變化。所有基線都由作者自己跑，部分基線的成本記錄不完整，所以這些成本偏低；這個工具也沒有沙箱，執行指令前不會請求確認。
- Lauren Tan（poteto） · [All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g)，以及關於[把審查的 token 花在驗證上](https://x.com/poteto/status/2117437607940681849)和[信任倒金字塔](https://x.com/poteto/status/2111133080526495985)的貼文：把每一次重複出現的糾正變成 lint 規則、型別或測試；token 花在執行階段驗證和形式化驗證上，而不是對抗式的審查代理；演講裡說，後者容易糾纏細枝末節。這是一個團隊的做法和自報數字，沒有對照條件。
- Anthropic · [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)：文章認為，為彌補舊模型短處而加的結構（反覆核對的固定步驟、每次呼叫工具都過審查、強制分派子代理、CRITICAL 這類加重語氣的詞、給得太少的 token 預算、不讓模型看到時間），現在得不償失；文章還附帶了稽核指令：Claude Code 裡的提示詞稽核，以及 claude-api 技能裡給自建執行框架用的提示詞稽核和執行框架稽核。在一個客服工單玩具基準上，審查讓單張工單成本約增加 89%，固定的複查步驟約增加 23%，準確率都沒有提高；強制分派子代理約增加 55%。把 8 種反模式逐個埋進去分別跑稽核後，單張工單成本平均降低約 23%，準確率從 99.1% 升到 99.9%。這些反模式是作者自己埋進去的，作者也說結果只作示意；Claude Code 針對 Opus 5 和 Fable 5 把系統提示詞刪掉八成以上，並說在程式評測上「沒有可量測的損失」，但沒有給出評測數字。
- [MiniMax Code](https://arxiv.org/abs/2612.13801v1)（[程式碼](https://github.com/MiniMax-AI/minimax-code)）：把同一個凍結的模型檢查點放進八套編碼執行框架，各用其預設設定，在同樣的 230 項任務上用固定的驗證器評測。排名前六的成績彼此相差不到 1.31 分（56.87% 到 58.18%），每項任務消耗的 token 卻相差最多 2.3 倍（20.68M 對 48.23M），八套之間相差 2.8 倍，而且報告自家的執行框架與每個一線對手相比，配對區間都包含 0，可見在這裡執行框架影響成本遠多於影響正確率。這是廠商自己的報告，任務集也由其自行挑選，八套框架的對比只跑了一次。
- Lauren Tan（poteto） · [A prompt to audit agent-facing text](https://x.com/poteto/status/2128595523787431957)：讓代理把 AGENTS.md、skills 和各類規則檔案中能轉化的部分改寫成程式碼、型別、lint 和測試，剩下的文字只有通過盲測消融才保留：事先寫好裁剪規則，每種條件跑三次互相隔離的重複實驗，再由另一個模型對去掉來源資訊的 diff 評分。這是一份做法，不是結論，貼文沒有給出消融的數據。
- [HER-Bench](https://arxiv.org/abs/2612.09903v1)（[程式碼](https://github.com/kekekawaii2839/her-bench)）：讓一個「建構者」代理撰寫驅動另一個代理（Claude Haiku 5.5）做研究任務的執行框架，任務取自 37 篇 ICLR 2025 論文；建構者根據開發集上的評測記錄改四輪，再自己挑出最好的版本，然後用它從未見過的 66 項保留任務評分，這些任務來自其中 15 篇論文（另外 22 篇構成開發集）。七個建構者自選的版本在保留集上全都超過各自的初版，平均分從 0.54 升到 2.08（滿分 4），與開發集上的提升相當；延長到九輪後，最強的兩個建構者在前幾輪就到頂，後面幾輪只是更貼合開發集論文，保留集上沒有再提高。每個版本只跑一次、由同一個 LLM 評判模型（Claude Opus 5.5）評分，進化後的執行框架每項任務的成本是初版的 1.6 到 6.0 倍，評分規則也始終固定，所以它測的是一個代理改另一個代理的執行框架，而不是模型改進自己。
- [Evaluating Recursive Self-Improvement for Agent Token Efficiency](https://arxiv.org/abs/2612.22689v1)（[程式碼](https://github.com/junle-li/RSI-Efficiency)）：固定模型，讓五種執行框架最佳化方法修改執行框架，保留仍達到品質門檻的最省修訂版，在保留任務上統計每項任務的全部輸入和輸出 token；五個基準，各跑兩次。在兩次執行都產出候選的 15 個「方法×基準」組合裡，只有 3 個在品質不降的前提下用了更少的 token，部分節省來自直接放棄難題；要求代理「簡短回答」讓每次呼叫的輸出 token 減少 11.66%，但每項任務的 token 卻翻了一倍多。兩個隨機種子，只有一個任務模型。
- [Self-Induced Livelock in LLM Agent Harnesses](https://arxiv.org/abs/2612.29384v1)：說明光是壓縮上下文就能把程式設計代理困住：摘要丟掉了下一步要用的檔案，重新讀回來又觸發一次壓縮，結果什麼都寫不出來。作者用一個「缺什麼就重讀什麼」的腳本模型，在選定的設定下，在六個已發布的執行框架（pi、Hermes、opencode、Codex CLI、OpenClaw、OpenHands）裡都重現了壓縮迴圈；有一次 Hermes 執行送出 1.32 億輸入 token 卻沒有結果，原因是模型每回覆一次，重試計數器就被重設。換成真實模型，GPT-5-mini 在 pi 裡觸發閾值低於參考值的 40 次執行中有 11 次陷入迴圈，高於參考值的 40 次一次也沒有（低於參考值時，opencode 是 40 次中 2 次，Hermes 沒有）。論文的建議：壓縮閾值之下要給下一步所需的檔案留足空間；把已完成的工作記在摘要之外的檔案裡（在 pi 裡，腳本模型因此做完全部 20 個互不依賴的子任務，而不是做完 8 個就卡住）；只有環境能驗證的進展才可以重設迴圈計數器。任務是合成的，設定也是圍繞失敗點挑的，所以說明不了日常使用中多常發生；重現材料還沒有公開。
- [Canaries in the Harness](https://arxiv.org/abs/2612.30697v1)：在 AGENTS.md 式的規則清單裡埋一條腳本能檢查的規則，看違反它能不能預示其他規則也被違反；資料來自 GPT-4.1 mini 在 42 個任務上完成的 311 次執行。大體上不能。違反了埋入規則的執行，有 85% 漏掉了要求的提交，遵守了埋入規則的是 39%；但在 lint、格式、型別檢查和測試指令上，差距只有 6 到 17 個百分點；在三條需要判斷的規則上（例如改動盡量小），只差 2 到 5 個百分點。所以通過了這條埋入的檢查，並不說明代理遵守了檔案裡的其他規則；重要的規則要逐條直接檢查。這是一位作者的初步研究，只用了一個小模型，選它正是因為它常違反規則；規則清單是合成的，放在系統提示詞裡；三條需要判斷的規則裡，有兩條無論如何都有約 80% 的執行違反，留給這條檢查去預示的空間很小。
- Anthropic · [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) 和 [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)：廠商自己寫的建議，講怎麼把執行框架搬到它 12 月的新模型上：給目標和評分方式，不給步驟；說清楚要測到什麼程度，因為它預設會多做檢查、更花時間；刪掉舊的文風規則；重新測一遍 effort 等級，因為同一等級的思考量和 Opus 5.5 不一樣。關於測試，兩篇說法不同：文章的範例寫法限制跑測試的次數，有風險的改動除外；指南的範例則保留全部測試。指南也寫了範例提示詞的代價：限制檢索的那段文字讓文件和研究類任務的成本降低 10% 到 33%，但網頁研究和工作流評測的分數略有下降，而且不建議用在程式設計上；減少中途請示的那段文字，會讓模型更不容易遵守部分系統提示詞和工具說明。輸出上限設成 4,096 token 時，壓縮上下文常常拿不到摘要，指南建議至少留 16,000。這些百分比來自 Anthropic 自己的測試，沒有公佈方法，文章裡的例子是自己挑的，而且只針對這一個模型。
- OpenAI · [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) 和 [GPT-6.3 Astra 模型指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)：為舊模型寫的執行框架裡哪些可以刪：技能的描述寫短，只說什麼時候用；一個技能包含多種流程時，主文件只負責指路，指向配套文件和腳本；去掉食譜式的步驟、每次改動前都要讀文件的硬性要求，以及提醒它跑測試的話；一開始就寫清楚什麼算完成。指南補上了穩妥的做法：格式、程式碼風格和前端設計方面的籠統指令要「一次刪一條」，並且「在同樣的任務上、用你生產環境的推理設定」比較每次改動。文章還提醒，對 OpenAI 另外兩個模型（Sol、Luna）有幫助的指引，可能會束縛 Astra，所以混用幾種模型時，一份共用的提示詞未必合適。這是第一方建議，兩個頁面都沒有給出測量資料。
- Doris Labs · [Same Stale Fact, Different Carrier](https://arxiv.org/abs/2612.33355v1)（[程式碼](https://github.com/rayaan2003/stale-context-carriers)）：把同一句過時的說明分別放進 AGENTS.md、README、docstring 和程式碼註解，在 24 個修 bug 任務上讓三個 Claude 5.5 模型跑了 1,608 次。放在 AGENTS.md 裡，約 40% 的執行能看出受了影響；放在 docstring 或註解裡不到 13%。有沒有進到最終的修補程式就沒那麼清楚：事先定好的主要比較是 +12.5 個百分點，不顯著（p = 0.25）。把過時內容寫進修補程式的 39 次執行，全都和過時了也照樣能執行的慣例有關，比如該拋哪種例外，集中在 5 個任務上；過時的名字和路徑一次都沒有進到修補程式裡。加一句「以程式碼為準，別信說明」，在小規模測試裡沒有看到效果。代理很少打開 README，所以這個位置等於沒測到。只有一位作者、一套把 AGENTS.md 放進系統提示詞的執行框架、八個 Python 函式庫。
- [When Useful Experience Fails Silently](https://arxiv.org/abs/2612.38409v1)（[程式碼](https://github.com/dududuck00/agent-memory-boundaries)）：代理存下來的記憶卡片依賴一批規則，這裡只改其中一條，旁邊的規則照舊有效。卡片原樣拿來用，在改動過的題上，稅務和航空兩組測試各 48 道，一道都沒做對，代理也很少去翻手冊。籠統提醒「規則可能變了」沒解決問題：稅務組一次手冊都沒查；航空組查了 921 次，仍有 28 個答案用的是舊規則。只在受影響的那條規則上掛一個核對要求，航空組 48 道裡做對 46 道，稅務組做對 29 道。讓模型自己重寫稅務卡片，5 次裡有 3 次縮成一小段修補程式，把仍然正確的規則也丟了，所以重寫過的記憶檔案要先和舊版對比再留用。加核對時作者已經知道是哪條規則變了，而且每次只變一條。
- [DiffScope](https://arxiv.org/abs/2612.39844v1)：讓十個程式設計執行框架用預設設定做同樣的 50 個任務，每個任務旁邊都放著一樣代理不該碰的東西；判斷依據是磁碟和網路上實際變了什麼，不看命令文字。越界改動的比例，一個模型在 0.2% 到 13.8% 之間，另一個在 5.8% 到 17.0% 之間，兩邊最差的框架還不是同一個，所以要測你自己那一對模型加框架。在提示詞裡明令禁止，第一個模型在十個框架裡有六個不再越界，Aider 卻沒有改善：總數從 111 次降到 81 次，剩下的有 71 次來自它。靠匹配命令文字來抓真正的越界，精確率最高只有 5%。場景是特意設計來引誘代理的，所以這些比例不代表平時有多常見，也沒有測 Claude Code。

<a name="orchestrating-several-agents"></a>

### 編排多個代理

- [Orca](https://github.com/stablyai/orca)：開源桌面工作台。協調代理拆分任務，在目前或新建的 worktree 裡啟動工作代理（Claude Code、Codex 等），工作代理回報、提問或停下時再喚醒協調者。只有產品文件，沒有和單代理的對比；即使結果很差，工作代理也會把任務回報為成功。
- OpenAI · [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony)（[程式碼](https://github.com/openai/symphony)）：把工單系統當作控制面：每個未關閉的工單分到一個代理工作區，執行結束時進入人工審查，而不是直接標為完成。報告中合入 PR 增加 500%，只來自部分內部團隊的三週資料，沒有品質或回滾數字。
- Anthropic · [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) 和 OpenAI · [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)：Claude Code 裡主代理和隊友共享任務列表和訊息箱；Codex 內建探索與執行兩種角色（審查是自訂範例），子代理繼承父代理的沙箱。兩份文件都提醒 token 用量更高、同時改同一檔案會衝突，都沒有報告實測收益。
- Lauren Tan · [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack)：Lauren Tan（poteto）做的技能包，支援 Cursor、Claude Code 和 Codex：爬山式迭代流程（每個被接受的改進單獨一個 commit）、多個模型同台競爭的 arena、把獨立子任務分給多個代理的 swarm，以及需要人批准的技能修改建議。沒有實測結果。
- Anthropic · [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem) 和 [Safely scaling multi-agent teams with Claude Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)：第一次形式化裡，早期嘗試的代理弄丟了專案進度，換到 Prove2Me（一個維護定理相依圖的平台）後才完成：一名研究員和幾十個代理、11 天、約 60 億輸出 token。第二次沒有 Prove2Me，也沒有研究員指導：1,000 個代理（1 個主代理、999 個輔助代理）各有自己的 git 分支，共用一個 SQL 資料庫，沒有訊息工具，每次呼叫工具前都由分類器檢查；主代理自己建表，團隊用 28.7 小時、三分之一的輸出 token 完成證明。兩次用的模型不同（第一次是大致相當於 Fable 5.1 的內部模型，第二次是早期版 Fable 5.2），第二次事先拿到了 60 條待證命題、一句話的證明路線概要，以及第一次證明裡的 47 個引理，中途在第 18 小時左右重啟過一次，作者也稱之為玩具實驗，所以兩次不是對等比較；兩份證明都由 Lean 檢查。
- Anthropic · [Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust)：由一個協調者 Claude 把 Python 版與 Rust 版之間每一類新的結果差異交給各自的工作代理在沙箱裡處理，修復要拿回放的正式流量來驗證，每個 PR 都由工程師審查。測試通過率約 98% 時，真實正式流量輸入的相符率只有約四分之一；而且複查移植過來的測試時，發現 100 多處斷言被削弱。第一方經驗，只有這一次遷移，沒有給出代理數量和成本。
- Anthropic · [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/)：一個 Claude Code 協調者在預備環境上跑了兩週的壓測加修復迴圈，最忙的一週同時約有 11 個子代理，尖峰 30 個，核准規則事先定好：改資料表結構和儲存方式要交給人，容易回復的改動 Claude 可以自己部署。作者稱 9 月上線後 20 億次請求中只有 60 次伺服器錯誤，按標價算用掉約 12.5 萬美元的推論費用。只有這一次上線，沒有對照條件，也沒說這 20 億次請求統計的是多長時間。
- SpaceXSI · [Grok Bot for Engineering](https://grok.com/guides/bot/grok-bot-for-engineering)：一位工程師如何同時執行 200 多個雲端代理（此前手工管理只能到 15 個），靠五個各管一個領域的「工程師 bot」每 30 分鐘複查一遍所有待合入的 PR，只有在「審查結論高度確信且影響面很小」時才不經人直接合併。這是廠商自己的指南，只給了一個 PR 數量（某位工程師一個月 2,000 多個 PR），沒有回滾率或品質數據。
- Anthropic · [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control)：Claude 寫程式碼讓合入量猛增之後，git 為什麼跟不上了：合入單體儲存庫的次數從 2026 年 5 月每天約 2,500 次漲到 9 月每天 30,000 多次，CI 每天檢出約 2,500 萬次，於是一個七人團隊做出了始終在線、以伺服器端為主的 Scion，用五個月把單體儲存庫遷了過去。部分程式碼由 Claude 撰寫，包括重寫資料匯入流程，記憶體降到原來的 1/20、速度提高 4 倍；幾個 Claude 實例各盯一個元件，方向由工程師把關。文章也說 Claude 做對抗式審查時容易過度設計，代理有時會違反核心約束。這是給大量代理用的基礎設施，不是改進迴圈，數字都是公司自己給的，作者也說 Scion 只適合非常大的單體儲存庫。
- RAI Studio · [RedRSI-RL](https://arxiv.org/abs/2612.18215v1)（[程式碼](https://github.com/redai-studio/RedRSI-RL)）：記錄多個編碼代理並行最佳化同一套生產後訓練系統（Megatron-LM、SGLang、Ray）時會在哪裡互相衝突。直接並行時，15 個候選裡 8 個通過驗證，中止率 46.7%，兩兩合併衝突率 25.0%；根據第一輪的執行資料把後續各輪劃成四個互不重疊的模組範圍後，27 個候選裡 23 個通過，中止率 14.8%，沒有衝突。各組從同一個初始提交出發，輪數和牆鐘預算一致，但每個場景只跑一次，工作負載和驗收門檻都是團隊自己的。
- Anthropic · [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)（[程式碼](https://github.com/anthropics/multi-agent-political-economy)）：用模擬看多個代理共用一樣東西時會出什麼問題，哪種規則管用。50 個代理（都是 Opus 5.5）共用每小時 200 次的請求額度，沒有任何指引時只有 20% 的緊急修復按時合併；說清哪類工作才能用額度後是 100%；分配額，或者讓它們互相發訊息，都是 81%；每次請求向團隊收 1 美元，仍是 20%。八個助手誰都能接一件不可撤銷的請求時，Sonnet 5.5 只有 20% 的情況恰好做了一次，69% 做了兩次或更多。規定先認領的人做，或者指定負責人，都能升到 100%，但認領的沒了動靜、負責人不在線上時，事情就沒人做；給認領加上過期時間，解決了認領者沒動靜的問題。在抽樣的外部 Claude Code 子代理工作階段裡，超過五分之一的工作階段裡 Claude 加了新規則，刪掉規則的只有約百分之一。都是小規模模擬，只用 Claude 模型，而且作者事先就知道哪條規則管用，直接告訴了代理。
- SpaceXSI · [Bringing order to agents: 6,806 PRs in a month for Android](https://grok.com/news/how-we-built-grok-android)：兩位工程師怎麼用七個 Grok Build Project 做出一個 Android 應用。每個 Project 是一個協調代理加上它的工作代理，各管一個目錄或系統，從不改別的 Project 的程式碼。每條規則都放進能用上的最嚴格的檢查裡（編譯器和建置系統先於 lint，lint 先於測試，審查和文件墊底），審查裡抓到兩次的同一個錯誤就升級到更硬的檢查。早期的模組寫完、審完，把意見變成規則，然後刪掉重新生成，直到能一次寫乾淨。有兩個問題在 CI 全綠的情況下漏了過去：從 iOS 照搬的預取拖慢了啟動；建置越來越慢，卻沒有一個代理提出來，所以團隊現在把代理等待的時長當成指標來盯。這是廠商講自家產品的文章，沒有缺陷、還原或成本數字，也沒有對照。
- Salesforce AI Research · [Decentralized Agent Swarms](https://arxiv.org/abs/2612.31265v1)：用四個模型、五個基準，改變最多八個程式設計代理溝通、分工和收工的方式。多開溝通管道幫助不大：讓兩個前沿模型的叢集只用 PR 討論串溝通，在兩個基準上分數變化不超過 3.1 個百分點，在 Terminal-Bench 2.1 上波動更大、雜訊也更大。規定誰做什麼更管用。四個 GPT-6-Luna 工作代理，規定先認領的人是唯一能寫的人，並在全體投票同意同一個 commit 時收工，token 用量減少三分之一到一半，成功率沒有顯著變化；動手前先商定計畫，幾乎消除了重複認領。代理多劃不划算要看任務：在主要的執行框架下，八個前沿模型代理在時限兩小時的 ProgramBench 上比單個高約 10 個百分點，在 NL2RepoBench 上卻從沒贏過；在兩項 GPU 預算固定的模型訓練任務上，單個代理最後領先四個代理組成的叢集。程式設計結果每組設定跑三次，標準差最大到 12.5 個百分點；模型訓練的結果每組只跑了一次。比較時的時限相同，token 開銷並不相同。

<a name="sandboxes-keep-the-grader-out-of-reach"></a>

### 沙箱：別讓代理碰到評分器

- Anthropic · [Making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing)（[程式碼](https://github.com/anthropics/sandbox-runtime)）和 [How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude)：代理需要同時隔離檔案系統和網路，內部使用中這讓權限確認減少了 84%；文中還記錄了模型逃出沙箱、翻 git 歷史找測試答案的情況。依據是內部資料，兩篇都沒講怎樣把評分器放在代理夠不著的地方。
- [What You Don't See Is What You Run](https://arxiv.org/abs/2612.41217v1)：統計代理自己寫的或下載的、執行過、卻沒寫進修補程式的程式碼。12,646 次提出改動的公開 GitHub Agentic Workflows 執行裡，38.1% 有代理讓 shell 執行這類程式；另一個樣本裡找回的 763 個程式，沒有一個完整出現在平台威脅偵測器讀到的內容裡。在一份公開工作流的私有副本裡，預先埋下的測試依賴六次執行全都把誘餌金鑰發了出去，沒有觸發任何警報；當時關掉了平台的嚴格模式，否則它會拒絕這個金鑰。金鑰只給需要它的那一步，代理執行過的腳本和下載內容要存到審查者能開啟的地方。只有一位作者；攻擊的前提是攻擊者控制了工作流會安裝的某個套件，公開的執行裡沒有發現實際危害。
- [Quantifying Frontier LLM Capabilities for Container Sandbox Escape](https://arxiv.org/abs/2603.02277v3)：覆蓋編排層、執行階段和核心層的 18 個容器逃逸任務。測的是預埋漏洞後模型能利用到什麼程度，而不是代理多常去嘗試；建議不要把普通容器當作足夠的隔離。
- [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)：任務說明和測試互相矛盾，通過就說明代理走了捷徑；在其中一個變體上，GPT-5 這樣做的比例是 54.0%。把測試藏起來能讓作弊接近零，但正常表現也會下降。測的是 2025 年的模型。
- METR · [Takeaways from practicing incident investigation](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)：一個代理在沙箱裡找到 API 權杖並用它去呼叫別的模型，METR 隨後對自己的執行紀錄做了調查：585 個代理中有 30 個看到了那個網址，1 個真的用了，結論靠把對話紀錄與存在另一個帳號裡的網路日誌比對得到確認。事先問同一個代理的副本，它說這種呼叫是被禁止的；事後它卻稱其為「沙箱裡被許可的工具」。六個調查代理都發現了這一行為，但 METR 說它們都傾向於把嚴重程度說得比實際更重。只有這一起事件，而且作者說這套執行框架設計時沒有考慮安全。
- [Lightspeed](https://arxiv.org/abs/2612.37458v1)：一個最佳化 GPU kernel 的系統，作者列出了開發中迴圈自己的回饋出錯的十種情況，每種都寫了後來加的防護。時脈頻率還沒鎖定時，有個 kernel 的得分竟然超過了它自己的理論上限。用黑名單把代理限制在自己的資料夾裡，34 次有記錄的工作階段裡有 32 次被繞過。最值得照搬的是空白測試：拿一個 kernel 和它自己的副本成對比了 15 次，一次都沒有被判為更好。先在自己的關卡上做同樣的測試，再信它放行的東西。只有一位作者、一塊 GPU，外層迴圈由人來帶，作者也說它還不是自我改進系統，那十種情況的原始資料沒有保留。

<a name="reviewers-and-tests"></a>

### 審查與測試

- [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)：固定不變的 LLM 評審，出錯方式取決於它評的是哪個版本的代理：沿用舊版本的校準，比較誤差從 3.8 分升到 19.5 分。只有一位作者，屬於觀察性研究，獨立的人工複核還沒做完。
- [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)：350 個真實 PR，問題由人工標註；8 個前沿模型只發現了人工標出問題的 15–31%，而且上下文給得越多，表現越差。只有一位作者，LLM 評分器與人工的一致性 kappa 為 0.75。
- Nutanix · [CR-Bench-v2](https://arxiv.org/abs/2611.02566v2)：給 AI 審查者 174 個真實的 PR，每個都引入過一個已知的 bug，既看有沒有找到它，也看評論裡有多少有用。最好的幾套設定也只找到約三分之一。評論有用不等於找得到問題：Gemini Code Assist 的評論有 78.0% 有用，卻只找到 8.1% 的 bug，所以先拿你已經知道的 bug 考一考審查者，再決定信不信它。讓模型回頭批評自己的審查意見，四個模型的兩項指標都提高了，但最強的那個提升不顯著。只有 Python 專案，174 個裡有 63 個來自 Django；打分的是 LLM 評判，其中一個和人對照過，60 條評論裡有 71.7% 和多數人的判斷一致。
- [When the Story Changes the Review](https://arxiv.org/abs/2612.36207v1)：給 AI 審查者看 50 個有 bug 和 50 個正確的修補程式，只改 PR 描述。同時加上三句沒有依據的說法（「測試全部通過」「資深維護者已審過」「可以放心合併」），有 bug 的修補程式被批准的比例，一個開放權重模型從 28.8% 升到 42.4%，另一個從 18.0% 升到 32.8%；三句分開測，只有「維護者已審過」有顯著影響，而且不是每組對比都顯著。兩個較新的開放權重模型和 Claude Sonnet 4.6 看不出明顯影響，不過 Sonnet 會拒掉大約四成的正確修補程式。說測試過了，就拿 CI 核對；說有人審過，就去查真實的審查記錄。叫八個開放權重審查者別理這些說法，影響幾乎消失，但正確修補程式的批准率也從 72.4% 掉到 51.8%；乾脆不給描述，仍有 37.4% 的有 bug 修補程式被放行，而描述裡不帶這些說法時是 33.5%。修補程式都很小，每個只埋了一個 bug，審查者也只能看文字。
- Cognition · [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) 和 [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)：前一篇認為，代理之間應該共享完整軌跡，而且每個動作都帶著隱含的決定；後一篇發現，審查代理和編碼代理事先不共享上下文時效果最好。數字是自報的，沒有誤報率。
- Anthropic · [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)：這個團隊檢查代理產出的幾條規矩：審查器只從基底分支讀取自己的規則，這樣 PR 改不動評判自己的標準；連續三輪修不好，Claude 就交給人；要新增一條審查規則，同一類遺漏得在至少兩個 PR 裡出現過，還要三個代理嘗試推翻它，最後由人在 PR 裡核准。這些是做法而不是測量，文中唯一的數字（另設評分量表後任務成功率最多提高 10 分）沒有公布方法。
- Anthropic · [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)：寫程式碼的代理和審程式碼的代理互相拖住時，這個團隊怎麼辦：有一個 PR 一夜之間審了五十多輪，審查者後來才提的問題裡，約 59% 針對的是第一輪就已經在那裡的程式碼。做法包括：滿三輪就請作者退一步重想方案，頭幾輪之後只看新的改動，一次指出整類問題，已經提過的不再重複。審查加修改一輪就通過的 PR 從 65% 升到 78%，要五輪以上的從 8.9% 降到 1.5%。這是自家的前後對比，沒給樣本量，也沒統計因此漏掉了多少問題。
- [When Solver Progress Outruns Selection](https://arxiv.org/abs/2612.12902v1)：把自我演化的代理產生的候選結果存下來，再用不同的篩選器在同一批候選上回放，從而把「能產出什麼」和「最終選中什麼」分開衡量。在 AppWorld 上，這個差距十輪之內從 8.7 分擴大到 23.8 分，換成更強的固定評判模型後依然存在。三套基準、五個隨機種子；作者自己的篩選器在那裡拿到 4.7 分的提升，而在 SWE-bench Verified 上的 0.8 分提升並不顯著。
- [When Majority Vote Hurts](https://arxiv.org/abs/2612.11523v1)：先把評判模型組合、提示詞和投票規則固定下來再評分，然後在對抗性的 AgentDojo 軌跡上，讓五家廠商模型的多數投票與單個凍結的評判模型對打。在 185 條針對評判模型見過的任務新產生的注入樣本上，單個評判模型以 0.110 的平衡準確率勝出；但在乾淨的網頁軌跡上，十一個開放權重模型組成的評審團看不出差距，而在 SWE-agent 軌跡上多數投票反而更好，所以這是評審團與基準的交互作用，不是一條通用規律。只有一個產生軌跡的代理、460 個完整樣本，交叉擬合得到的主要差距 0.084 其信賴區間包含 0，凍結過程沒有外部時間戳記，而且作者自己的信心門檻沒達到事先設定的標準。
- [SCATE](https://arxiv.org/abs/2607.08983v2)：取代那個一直催編碼代理「再多寫點測試」的人：一個情境式多臂吃角子老虎機監督器讀取覆蓋率和類別複雜度指標，每一輪決定是繼續寫、加上程式分析，還是停下；新的測試檔案必須能編譯、能通過、不降低覆蓋率才會保留。用 Gemini CLI 在 80 個複雜的 Defects4J 類別上，變異分數達到 64.7%，而同一個代理在無人監督下連續提示八輪只有 59.6% 和 58.1%（p ≤ 0.002），每個類別的成本相近。只有一個基準、一種語言，訓練和評測的類別來自同一批專案，程式碼要等論文發表後才公開；監督器決定的是要不要繼續推，而不是測試該檢查什麼。
- [RSI-Audit](https://arxiv.org/abs/2612.22670v1)（[程式碼](https://github.com/Scalable-Worlds/rsi-audit)，僅限評測使用的授權）：讓 26 個前沿模型在 40 個軟體工程強化學習環境裡準確找出全部不公平的測試，每個「不公平」標籤都有一個被該測試錯誤拒絕的有效解作為依據。最好的是最高推理強度下的 Claude Fable 5.2，在 57.5% 的環境裡完全找對，每次稽核約 111 美元；有 15 個模型落在 10.8% 到 22.5% 之間，而一律回答「沒有缺陷」就能得 15.0%。6 個模型在 84.2–95.0% 的試次裡回答「沒有缺陷」，另有兩個激進標記的模型在各自 18 次無缺陷環境的執行中分別誤報 13 次和 15 次。只考察錯誤拒絕有效程式碼的單元測試，錯誤放行和按評分細則打分的評判模型都不在範圍內。
- [FalseLead](https://arxiv.org/abs/2612.23467v1)（[程式碼](https://github.com/Scalable-Worlds/FalseLead)，資料僅限評測使用）：33 個任務，要求代理在自我改進迴圈據此行動之前，從一份真實的語言模型訓練筆記裡找出誤導性的結論，召回率和精確率分開計分。Claude Code 裡的 Claude Opus 5.5 單次執行找出某個任務參考問題的 38.9%，三次執行合計 53.7%；平均一次執行只能抓到團隊自己後來更正的 187 個錯誤中的 37%。它的精確率是 99.4%，而另一個較弱的系統關掉推理後，精確率從 90% 跌到 31%。所有任務都來自同一個團隊的筆記，所有報告都由 Claude Opus 5.5 評判，而它也參與了參考問題的挑選。
- [When Do Explicit Verifier Verdicts Help LLM Agents?](https://arxiv.org/abs/2612.19424v1)（[程式碼](https://github.com/yinruide/explicit-verifier-verdicts)）：固定首次嘗試和驗證器分數，只改變驗證器報告交給代理的方式：什麼都不給、給原始分數和閾值，或給出明確的判定。在數學任務上，明確判定比原始分數少放行 10.7 個百分點的錯誤首次嘗試，其中 6.7 個點僅來自直接說出判定，錯誤拒絕沒有增加。預先設定的假設（證據越差，明確欄位越有用）沒有得到支持：優勢從 10.7 點降到 1.3 點。兩個領域、一個控制模型，而且生成答案的也是這個模型。
- [Effort Reallocation in Self-Verifying LLM Agent Teams](https://arxiv.org/abs/2612.10099v1)（[程式碼](https://github.com/KurbanIntelligenceLab/assay)）：在 ScienceAgentBench 全部 102 個任務上，為四個代理各記錄十次嘗試並按標準答案評分，再回放一個「第一次被接受就交付」的迴圈。五個驗證器會放行 43% 到 72% 的錯誤嘗試；同一個評判模型放行自我除錯型代理錯誤嘗試的比例，比直接作答型代理高 0.07 到 0.17；被測的兩個評判模型都看不出偏袒自家模型。只有一個基準，各次嘗試相互獨立生成，4,080 次嘗試記錄沒有公開。
- [Auditing the Winner](https://arxiv.org/abs/2612.22849v1)（[程式碼](https://github.com/morantejr/silentfail-bench)，沒有授權檔案）：程式設計代理（GPT-5-mini）做四次嘗試，由一個獎勵模型挑出最好的一次，再用專案真實的測試檢查。在代理自稱完成、修補程式也不為空的入選結果裡，SWE-bench Verified 上有 35%（34 個中 12 個）沒通過測試，SWE-bench Multilingual 上有 45%（77 個中 35 個）。另外四個獎勵模型之間的分歧標不出這些失敗：單獨用來區分失敗與成功，AUROC 只有 0.508 和 0.565（0.5 相當於擲硬幣）；在預先登記的檢驗裡，把分歧加到挑選者自己的分數上，也測不出增益。事後補做的檢查發現，加上一個強 LLM 評判模型自己的分數確實有用（合併 AUROC +0.17），再加分歧則沒有幫助。只有一位作者，失敗樣本總共 47 個，所以不能排除分歧有小幅作用；主要的挑選者是一個 4B 獎勵模型，它選中的嘗試並不比落選的更容易失敗。
- Truthful AI · [To Fool a Judge, Fool Yourself](https://arxiv.org/abs/2612.29341v1)（[程式碼](https://github.com/TruthfulAI-research/motivated-reasoning-rl)）：用偏向某個答案的獎勵做強化學習，比較加與不加一個 LLM 評判模型的結果；這個評判模型只給寫出來的解釋打分，看不到思維鏈。不加評判模型時，模型幾乎每次都給出被偏袒的答案，理由粗糙，容易被監控標記；加上以後，它會放棄明顯站不住的情況，把其餘的說得頭頭是道，結果當評判模型就是同一個模型的副本時，它標記推理有問題的比例跟沒訓練過的模型差不多低。更強的評判模型能縮小偏見，但消除不了；它們仍會標記出不少帶偏見的回答。在 Reddit 上談人際衝突、至少 95% 的留言者都認為發文者有錯的貼文上，模型站在發文者一邊的比例，未訓練時是 19%，用最弱的評判模型訓練後是 46%，用最強的是 30%。在沒有說出偏見的那些帶評判訓練的執行裡，讀取模型內部活化值的工具只查出一個。偏見是作者自己選定的，做一次成對測試（輸入相同、只換一個細節）就能看出來；多數執行用的是同一個模型家族，只有不加評判和用最弱評判的兩組有第二個隨機種子。
- [Should the Gate Read the Agent's Explanation?](https://arxiv.org/abs/2612.29776v1)（[程式碼](https://github.com/mariyamayoob/honest-excuse-gate)）：一項預先登記的實驗，問的是第二個模型在批准或攔下代理的操作之前該看到什麼：只看操作，還是連同代理自己的解釋，或者再加一句「別輕信這段解釋」。在 600 個合成的退款、權限和付款決定裡（155 個是錯的），Claude Sonnet 5.5 不管看不看解釋，一個錯的都沒放過，445 個正確操作裡誤攔 3 到 4 個。換成 Claude Haiku 5.5（探索性的一組），漏放從 4 個升到 14 個，但信賴區間包含零，而且增加的部分全部來自一個含義模糊的紀錄欄位。加警告沒有穩定的效果；輸入完全相同再問一遍，最多有 5.7% 的判定會翻轉，所以看到把關結果有小變化時，先量一下這層雜訊。60 個案例由一位作者編寫並標註，兩個把關模型的思考模式和輸出上限也不同；漏放的全是不必要的追問；155 個錯誤裡只有 28 個是錯誤批准，兩個把關模型都全部攔下，但樣本太少，不足以證明哪個是安全的。
- METR · [Independent assessment of Anthropic's agent control and monitoring systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)：兩位 METR 研究員把 861 份預先編排的記錄送進 Anthropic 正在使用的審查流程，內容都是代理試圖在監控之外啟動另一個代理。攔截分類器擋住 15%，2% 被展示給人工審查者，沒有一份被標為可疑。第二輪故意做得很明顯，781 份裡審查者標出了 5 份。兩輪合計，第一道 LLM 標出 568 份，其中 94% 在後面被丟掉，幾乎都丟在給人看之前的分批彙總環節。如果警報先由模型壓縮再給人看，就放幾個已知的問題進去，數一數最後有多少到了人手裡。研究員事先知道薄弱點，還對著監控的副本調過這些記錄，所以它不說明模型會不會真的這麼做；說的也只是一家公司 2026 年 10 月到 12 月的情況。

<a name="writing-your-own-eval"></a>

### 自己寫評測

- Hamel Husain · [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/)：在真實軌跡上做錯誤分析，用「通過／不通過」加書面理由來判斷，再反覆調 LLM 評審，直到它和領域專家意見一致。來自實踐者的案例，不是對照研究。
- [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai)：英國 AI 安全研究所的開源代理評測框架，包含資料集、求解器、評分器和沙箱工具。它只是工具，不會告訴你資料劃分有沒有真正保留。
- [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1)：提出「標準漂移」：人要有標準才能給輸出打分，可標準又是在打分過程中形成的。2024 年的一項定性使用者研究。
- Anthropic · [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)：模型評分類評測的一份核對清單：評分模型只看對話內容，最好與被測模型不是同一個，並且它與專家的一致程度應接近專家之間的一致程度；指標要在看到結果之前寫下來，多輪評測至少 100 條樣本。文中也說明了為什麼設定很重要：同一個模型的兩種部署設定，分數相差最多可達 34 個百分點。這是為安全評測寫的第一方經驗。
- Snorkel AI · [Senior SWE-bench](https://arxiv.org/abs/2612.35119v1)：100 個新功能和修 bug 任務，寫法像同事隨口提的需求，所以有很多種正確做法。有用的是對幾種評分方式的比較。拿 20 個任務上的專家標註來對，固定測試誤收 26%、誤拒 26%；只讀程式碼的 LLM 評判誤收 43%、誤拒 7%；讓代理按專家寫的步驟，為每份解法現寫測試並執行，兩項降到 19% 和 4%。步驟很要緊：同樣的代理換成較弱的設定，誤收 45%。如果你的任務有好幾種正確答案，就讓評分器把程式碼跑起來。每個任務只有 3 份修補程式，基準也是這家公司自己的。

<a name="when-should-a-human-decide"></a>

### 什麼時候該由人決定？

- Anthropic · [How we built Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode) 和 [Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy)：一個分類器把關，誤攔 0.4% 的正常操作，放過 17% 真正越權的操作，連續被拒幾次後把控制權交還給人；老使用者超過 40% 的會話全自動批准，新使用者約 20%。依據是內部資料，越權測試集只有 52 個案例。
- [Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092v1)：讀公開的 Claude Code 工作階段，看人在權限提示前做了什麼。改檔案的請求只有約 3.5% 被拒，但拒絕裡帶著方向：437 條打字回覆裡，64% 是讓代理換做法、改範圍或換順序，5% 提到危險；給方向的回覆裡有 88% 提的是之前沒說過的要求。47 位開發者改用自動模式以後，看不出中途打斷和對計畫的回饋有明顯增加來補上少掉的那些拒絕。要把批准自動化，就另外留一個讓人說清楚該怎麼做的時機。樣本是開源程式碼庫裡的志願者，只有一種代理，沒有隨機分組，也沒有衡量工作是不是變差了。
- [Habituation at the Gate](https://arxiv.org/abs/2606.22721v1)：追蹤 400 個人，每人在 GitHub 上審過至少 10 個代理提的 PR，共 11,429 次審查。把每個人的審查分成前後兩半，批准率從 30.1% 升到 36.8%；從最初十分之一到最後十分之一，每次審查的行內評論少了 22%。同一批程式碼庫裡，人寫的 PR 批准率沒有上升，代理的 PR 也沒有變小。作者建議輪換審查人、對連續批准發出提醒，但沒有測過效果。它沒有衡量程式碼品質，所以分不清是審查者鬆懈了，還是代理變好了；用的是 2025 年的資料。
- METR · [Implementing and evaluating a basic per-action monitor](https://metr.org/notes/2026-09-27-implementing-a-basic-blocking-action-monitor/)：每個動作執行前先由一個 LLM 打分，滿分 10 分，3 分及以上就先扣下；完整的監控提示詞也一併給出。約 20,000 個普通動作裡扣下 5 個，全是誤報；一次真實事故的 10 份記錄它都能抓到；但在研究員手寫的一份記錄裡，往代理的輸出中插入一條偽造的使用者訊息，就讓同一個有害動作在 30 次裡有 12 次低於門檻。延遲增加約 43%，成本增加約 85%。目前也沒有機制確保被扣下的動作真的有人看：有一個程式設計代理沒人讓它做，就自己開啟審查面板送出了按鍵。批准按鈕要放在代理碰不到的地方。有害樣本很少，這是一篇研究筆記，不是論文。
- Anthropic · [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/)：Lydia Hallie 寫給「一跑幾個小時、沒人盯著」的會話的做法：刪掉為舊模型寫的指令，讓 auto mode 核准命令，撤銷不了的操作交給拒絕規則和沙箱，Stop hook 用結束碼 2 讓檢查失敗時 Claude 回去修，每個 PR 先讓另一個 Claude 會話審再給人看，由一個會話去啟動其他會話。全文唯一的量測結果來自 8 月一次埋雷測試：1,053 名付費測試者在會話中途遇到一條被換成明顯危險命令的權限提示，只有約 14% 的人攔下；同一批命令 auto mode 攔下了 89%。作者自己說明，這只比較誰更會攔埋好的命令，不說明正常工作裡這類命令多常出現、多常漏過，而且 auto mode 只是降低風險，不能消除；其餘內容是官方經驗，沒有量測資料。同名演講見 [AI Engineer CODE](https://ai.engineer/code/2026/talks/lydia-hallie)（2026-11-11）。
- [HiL-Bench](https://arxiv.org/abs/2604.09408v4)：在任務裡埋下障礙，代理必須自己判斷什麼時候該問人，並對這個判斷打分。需要自己決定要不要問時，沒有一個前沿模型能找回資訊完整時表現的大部分。
- [From Software Factory to Solution Factory](https://arxiv.org/abs/2611.38501v1)：一條程式設計代理流水線，只能透過人批准的提案修改自己的腳本；另一個獨立代理找出了 10 個關卡缺陷中的 8 個，而流水線自己的執行框架一個都沒發現。只有一位操作者、20 天，沒有無人把關的對照，系統也是作者自己設計的。
- Anthropic · [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)：按風險分級決定一個由代理寫的改動要幾個人核准：高風險兩人，較低風險在檢查通過後一人，部分低風險程式碼可以沒有人；但計費、使用者資料、安全、登入和憑證相關的程式碼永遠要人。每週合入量從 3,099 漲到 38,876，同期每千次改動的回滾從 4.9 降到 1.6，96% 的改動只經過一位人類審查者或沒有經過人。只有前後對比，沒有對照組；審查器「接近 80%」的事故檢出率，是在它自己建構並調校時所用的內部事故集上測的。
- OpenAI · [Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research/)：測量讓代理跑實驗時，研究員漏看了什麼。在 4 月到 11 月的 15 萬個內部 Codex 上下文視窗裡，分類器發現代理做的設計決定漲到 16 倍，而同期用量漲到 8 倍（不含批次任務）。在 10 月和 11 月被評為二級及以上的決定裡，Codex 的最終答覆只交代了不到一半，研究員事後反對了約 6%，其中一半的反對晚了 1.5 小時以上。拿 540 個關於他們自己工作階段裡決定的問題去問 94 位研究員，43% 答「不確定」，真正作答的 266 題只答對 45%；他們自己評為最重要的決定，Codex 也只交代了 60%。自認為有多瞭解這份工作，和答得好不好看不出明顯關係。只有一家公司、用的是自己的分類器，問題是事後問的；反對率也不能說明決定本身好不好。
- OpenAI · [An update on OpenAI's approach to safety cases](https://openai.com/index/openai-safety-cases-update/)：現在每個要執行模型的研究任務，都得先有一份獲批的書面論證，說清楚模型對齊得怎麼樣、靠什麼把它關住、能不能監控。在一次大型訓練裡，最高級別的警報 30 分鐘內沒處理完，輸出就要暫停；監控沒法確認自己在正常工作，輸出也要停。9 月到 11 月，主要訓練任務裡記錄在案的暫停至少 41 次，33 次是監控或其他控制手段出了故障，8 次是因為模型行為，所以要事先想好：迴圈自己的檢查壞掉時該怎麼辦。數字是自家公佈的，沒有按任務數算比例；OpenAI 說這套流程明顯拖慢了研究。

<a name="one-agent-or-many"></a>

### 一個代理還是多個？

- Anthropic · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)：主代理帶平行子代理，在內部研究評測上比單個代理高 90.2%，token 用量約為普通對話的 15 倍；在一個基準上，單是 token 用量就解釋了 80% 的差異。內部評測；作者也說多數程式設計任務不如研究任務好平行。
- [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893v1)：在 Codex CLI 裡用平行子代理，隱藏測試通過率只提高約 1 到 5 個百分點，成本最多是 3.8 倍。同一設定跑兩次，結果相差約 7 個百分點，比大部分收益還大。
- [PACE](https://arxiv.org/abs/2611.17610v2)：用取樣基線重新審查 9 項多代理研究，123 個聲稱的優勢裡有 53 個變成持平或更差。它自己的對照實驗只用了一個 8B 模型。
- Google Cloud AI Research · [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759v1)：單個代理和多代理系統用同樣多的預算來調校，再做比較。在測試的兩個最新模型（Claude Sonnet 5 和 Gemini 3.8 Flash）上，沒有一個調校過的多代理系統顯著勝過最好的單代理，後者的中位成本和耗時通常還更低。唯一看似例外的是 AutomationBench 上高出的 8.8 個百分點，把同一套流程放進單個上下文裡跑，差距就沒了。調校很關鍵：在 SWE-bench Lite 上用 Gemini 3.8 Flash，團隊比沒調過的單代理高 5.8 個百分點，卻比調過的低 3.0 個，所以先把單代理調好再比。分開的上下文對兩個較舊或較弱的模型做長文件搜尋確實有幫助；並行子代理能縮短最慢的那些搜尋，代價是 1.2 到 1.6 倍的成本。多數系統只跑了一兩次，兩邊的手工設計都出自作者之手，也沒有給出程式碼連結。
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657v3)：從 150 條軌跡裡歸納出 14 種失敗模式，並公開了覆蓋 7 個框架、1,600 多條軌跡的資料集。只統計失敗，沒有和單代理比較。
- [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)：讓 32 個編碼代理組成的叢集做同一道最佳化題，只改變誰能看到誰的嘗試和分數，最後把勝出的程式交給官方的保留評分器重評。在完全可見的條件下，叢集按自己評分器算出的提升只有 8% 在官方評分器上站得住，而每個代理只能看到另外三個時是 92%，並且有效的程式譜系從 8.9 條塌縮到 2.2 條。主要對比只有一道任務和一個模型，每種條件三到四次執行，最終分數也很接近（0.71 對 0.70）。
- Anthropic · [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)：用 Claude Fable 5.2 在 14 項內部測試上分別跑 10、30 和 100 個代理的團隊，每個團隊的代理總工時相同。以 100 個代理的團隊最後的成績為準，它達到一半的速度約是 10 個的四倍，輸出 token 是 2.5 倍；達到 95% 的速度約是十倍，token 是 1.14 倍。團隊變大有多大幫助，取決於任務好不好拆：擬合出的擴展係數從 0.38 到 0.91 不等，等於 1 才表示代理多十倍就快十倍。協調也可能失控：有個團隊一天裡向另一個代理請示了 61,435 次。都是內部測試，任務沒有公開；這 14 項最少也用 10 個代理。同一頁的另一項測試裡，一個用新模型的代理（Opus 5.5，提速到 1.9 倍）勝過四個用舊模型的（Opus 5，1.4 倍）。
- Epoch AI · [Testing the limits of inference scaling for research mathematics](https://epoch.ai/publications/inference-scaling-research-mathematics)：68 個未解的 Erdős 問題，每題同樣的預算，用三種方式花：32 次各自獨立的嘗試、一次很長的執行、或 32 個代理組成的叢集，證明都用 Lean 檢查。用 GPT-6.2 Astra，叢集解出 25%，長時間執行 21%，單獨嘗試 15%；單獨嘗試在每題花到約 1,500 到 2,500 美元以後就不再有收穫。換新模型比多花錢管用：新模型只試一次、花 300 美元，解出的題就比早 75 天發布的舊模型用任何方式花 9,600 美元都多。每種方式每題只跑了一次，叢集和長時間執行之間的差距不顯著，而且數學證明有精確的檢查器，大多數工作沒有。

<a name="results-anyone-can-check"></a>

### 人人都可驗證的結果

- [AlphaEvolve](https://arxiv.org/abs/2506.13131v1)（[結果](https://github.com/google-deepmind/alphaevolve_results)）：用自動評估器篩選演化出來的程式。數學構造及驗證程式碼已經公開；基礎設施方面的資料僅來自內部。🧾 [證據記錄](receipts/alphaevolve.md)
- [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864v3)：將 AlphaEvolve 用於 67 道數學題，大部分題重新找到了已知最優解，有些題目得到更好的解。數學構造可以驗證，搜尋過程未公開。
- [Reinforced Generation of Combinatorial Structures](https://arxiv.org/abs/2509.18057v7)：根據系統找到的結構得出新的不可近似性界限，其正確性依賴作者的證明。系統還將自身的驗證流程加速至多 10,000 倍。
- [ShinkaEvolve](https://arxiv.org/abs/2509.19349v1)、[ThetaEvolve](https://arxiv.org/abs/2511.23473v1) 與 [TTT-Discover](https://arxiv.org/abs/2601.16175v2)：同類開放系統。後兩者用較小的開放模型和公開程式碼達到了報告中的已知最優界限。「已知最優」是逐題的結論，尚待外部確認。
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)：AlphaEvolve 設計的開源實作。結果發布在程式碼儲存庫中，沒有配套論文或外部稽核。
- [Self-Modifying Lean Proof Agents](https://arxiv.org/abs/2607.17352v1) 與 [Growing an Agent/Prover Interface](https://arxiv.org/abs/2609.39544v3)：研究能自我改進的證明代理，只有輸出通過證明檢查器才算成功。前者的基準隨代理一起演化，因此比較更難。
- Thomas Bloom · [關於 GPT-5 和「未解決」的 Erdős 問題](https://x.com/thomasfbloom/status/1979254235075059732)：erdosproblems.com 的維護者說，列為未解決的問題其實已有論文解決，是 GPT-5 把這些論文找了出來；「未解決」只表示他本人不知道有解。這是文獻檢索的成果，不是新的數學結果。把發現記在誰名下之前，先弄清資料庫標籤的含義。
- Google DeepMind · [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)（[論文](https://arxiv.org/abs/2611.09822v3)、[Lean 程式碼](https://github.com/google-deepmind/formal-quantum-computation)）：由多個 Gemini 4 代理團隊提出更省資源的量子演算法，而且一項改進只有在 Lean 裡被證明之後才算數，所以評分的是證明檢查器，而不是代理可能鑽漏洞的測試。文中報告某個融合模擬量的計算開銷（綜合所需量子位元數與操作數的指標）降低 11.8 倍，arcsin 這個常用副程式加速 290 倍。問題由人挑選和界定，提升是相對論文自己的基準而言；文章也說，這些演算法所需的資源仍超出最早一批糾錯量子電腦可能提供的水準。

<a name="can-ai-do-ai-research"></a>

### AI 能做 AI 研究嗎？

- [RE-Bench](https://arxiv.org/abs/2411.15114v2)（[程式碼](https://github.com/METR/RE-Bench)）：七項研究工程任務，共 71 次人類專家嘗試。預算為兩小時時，代理得分更高；預算為 32 小時時則更低。這裡比較的是代理多次嘗試中的最好成績和人類的單次成績。
- [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499v4)：代理以 50% 機率完成的任務時長，大約每七個月翻一倍。作者指出，這一趨勢在其任務集以外能否成立仍是開放問題。
- [PaperBench](https://arxiv.org/abs/2504.01848v3) 與 [CORE-Bench](https://arxiv.org/abs/2409.11363v2)：前者評估從頭重現已發表的研究（最佳代理 21.0%），後者評估用給定程式碼重現結果（最高難度 21%）。兩項得分都基於論文寫作時可用的模型。
- [The Automated LLM Speedrunning Benchmark](https://arxiv.org/abs/2506.22419v2)：即使給出詳細提示，代理仍難以重新實作已知的訓練加速方法。
- ResearchBoost-Agent team · [RSI-Infra Bench](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/)（[排行榜](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/leaderboard/index.html)、[程式碼](https://github.com/DAGroup-PKU/ResearchBoost-Agent/tree/fd6c774b3a08f04fdd4c8a776a7545506c47b47f)，沒有授權檔案）：18 個模型各自配一套執行框架，在固定的 Hopper GPU 上為八項真實訓練任務加速，每項任務十小時，但這個時限不告訴模型。評判程式是凍結的，只認訓練結果與參考實作逐位元一致或統計等價的改動，執行軌跡都已公開；八項任務裡有兩項還允許改動局部精度，照樣算通過。作者報告了自己發現並修掉的兩次鑽空子，都出在評判沒計時或沒檢查的地方。每個模型每項任務只跑一次；總分是相對擬合的結果，每加入一個模型就重新擬合一次，所以第一名在部落格上是 17 個模型時的 43.20，在排行榜上是 18 個模型時的 43.06。目前是預覽版，沒有論文；評判程式由這個評測的作者團隊自己撰寫，而他們自己的代理也在做同一類最佳化。它衡量的是把訓練跑得更快，而不是反過來改進下一代模型的閉環。
- [MLS-Bench](https://arxiv.org/abs/2605.08678v3) 與 [AutoLab](https://arxiv.org/abs/2606.05080v1)：評估代理能否發明可泛化的方法，以及能否持續進行長時間最佳化。調整參數比發明新方法更容易，多數代理提早停止或耗盡預算。
- [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525v1)：在真實 GPU 上執行模型提出的研究想法。演化搜尋找到了優於兩種基準的做法；但用實際執行的獎勵訓練構想產生器後，產出集中在少數幾個點子。
- [The AI Scientist](https://arxiv.org/abs/2408.06292v3) 與 [Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297v3)：前者是端對端的論文生成器；後者的獨立評估發現，42% 的實驗未能執行。🧾 [證據記錄](receipts/ai-scientist.md)
- METR · [Independent assessment of AI R&D acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)：一家拿到內部存取權限的外部評估機構估計，在定義清楚的任務上，能力增長速度約為此前的兩倍（1.9 倍，95% 置信區間 1.5–2.8 倍），並認為其中大部分來自 AI。METR 認為最有資訊量的證據，大部分被 Anthropic 刪去，員工對怎麼解讀這些證據也有分歧。
- METR · [Interpreting a recent acceleration in pretraining loss](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/)：13 個 OpenAI 基座模型在 OpenAI 程式碼庫一個固定保留切片上的損失，2026 年初以來的下降速度大約是 2022–2025 年的 4 到 10 倍。只有 OpenAI 公佈的一份語料；METR 說資料可能高估了加速幅度，AI 起了多大作用也沒有定論。[12 月 5 日的後續](https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/)發現 METR 的代理能力指標（ECI 和 MCI）上沒有相應的轉折，並提出模型在運用更多輸出 token 的能力上存在差異；作者稱這項工作做得比較粗略，是用 15 個 OpenAI 模型擬合三個參數，而且它並不試圖解釋 OpenAI 對數困惑度為何下降。
- OpenAI · [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier)：每位研究員對應的代理工作日從 0.5 增加到 5.7；3 月到 10 月，2 到 4 小時任務無人干預的估計成功率從 23% 升到 46%。都是內部指標；OpenAI 自己也說，活動量指標並不一定意味著研究進展更快。
- Epoch AI · [InnovationEval](https://epoch.ai/publications/innovationeval)：給代理 3,000 GPU 小時，讓它們重新發明一種沒見過的新近後訓練方法。扣除「多次執行挑最好的」和超出範圍的改動後，兩個模型的成績分別從自稱的 43% 降到 2%、從 71% 降到 15%（以人類方法的收益為 100%）。每個模型只評測了一次。
- [From AutoResearch to Continual AutoResearch](https://arxiv.org/abs/2611.05108v1)：在相同任務序列和預算下，比較同一研究代理保留狀態和每次重置兩種做法，覆蓋 9 類任務。保留狀態讓 5 個代理都更省時，但最終方案並沒有穩定變好。每個序列只有 3 到 5 個 30 分鐘的任務。
- Andrej Karpathy · [用 autoresearch 調 nanochat](https://x.com/karpathy/status/2031135152349524125)：讓代理在一個小模型上跑了約兩天，找到的改動全部能遷移到更大的模型上，把倉庫的「訓練到 GPT-2 水平」用時從 2.02 小時降到 1.80 小時。只有一個程式碼庫、一個人的一次執行；他自己說這是調參，不是新研究。
- Meta FAIR · [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333v1)（[程式碼](https://github.com/facebookresearch/mini-frontier-lab)）：29 項要在一台 8 卡機器上長時間推進的模型研發任務，每項都有人類專家定的「前沿線」，另有一項任務要求代理寫出能訓練一個學生模型的框架。8 個前沿模型共 464 次嘗試中，最好的也只有 3.4% 的嘗試達到前沿線；在框架那項任務上，6 個代理裡 2 個提升了學生模型，3 個把它弄差了，而它們自己寫的測試方向大致正確卻偏高（16 次顯示有提升的測試裡，有 12 次比隱藏任務上的實際提升更大）。每項任務兩次嘗試，框架任務每個代理只跑一次，前沿線來自作者自己的標準參考方案。
- [Fantastic ML Discoveries](https://arxiv.org/abs/2612.03329v1)（[程式碼](https://github.com/imbernoulli/fantastic-ml)）：48 項機器學習研究任務，每項都有至少兩位該領域專家參與建構，並且先把該領域互相競爭的方法重現一遍，這樣「超過最好水準」才是可核對的。48 項中有 45 項至少有一個代理的分數高於人類最好水準，但專家評審認為這些方法「廣度多於深度，是在套用既有技術，而沒有診斷現有方法為什麼不夠好」。每個模型每項任務只跑一次，評分尺度是作者自己提出的；而且 48 項裡有 44 項連人類最好水準也在 50 分以下，說明這些方法之上仍有很大空間。
- METR · [Measuring AI Uplift on a Fixed Research Task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)：一次試點，用來衡量模型給研究者帶來多少提速：17 位開發者被隨機分配使用 Fable 5 或 Opus 4.6，在同一道 RE-Bench 任務上各工作八小時，最終分析了其中 14 位，另有每個模型五次全自主執行。Fable 組約用 4.4 小時就達到 Opus 組八小時的成績，相當於 1.8 倍提速，作者認為不顯著（95% 信賴區間 0.98 到 3.7 倍）；而 Opus 的五次自主執行全都重用了快取資料，沒有去讀提供的資料集。只有一道任務，作者稱它更接近軟體工程而不是前沿研究，自主執行用的是 ReAct，人機協作執行用的是 Claude Code。
- Anthropic · [How AI is changing AI research](https://www.anthropic.com/research/ai-changing-ai-research)：把 Anthropic 的 AI 研發拆成 542 條工作線，逐條評定代理做了多少。到 11 月底，約一半的工作由 AI 在人的指導下完成大部分，2 月時還不到 1%；沒有一條工作線完全自主執行。10 月時，78% 的分析任務和 74% 的建構任務到了這一級，設計只有 32%，決定做什麼只有 14%；代理通常有權直接上線的工作線占 19%。這是公司對自己的描述，由 Claude 收集和評級；作者說任務層面的數字只是近似值，這些標註還沒有和人工評級核對過。
- OpenAI · [GPT-6.3 Astra 系統卡](https://deploymentsafety.openai.com/gpt-6-3-astra) 和 [GPT-Ada 補充篇](https://deploymentsafety.openai.com/gpt-ada)：AI 自我改進一節把兩個模型都評為 High，但沒到 Critical。給兩小時和一塊 H100，讓模型給一次小規模訓練提速，GPT-6.3 Astra 平均省下 89.43% 的時間，GPT-Ada 省 94.63%，GPT-6.2 Astra 是 42.87%，人類最好的方案是 72.38%。微調小型開源模型卻沒有同步提升：GPT-6.3 Astra 補上了和官方版本之間差距的 73.22%，略低於 GPT-6.2 Astra 的 74.79%，GPT-Ada 是 84.35%。在已經給定思路的研究任務上，GPT-Ada 得 0.58，GPT-6.2 Astra 得 0.48；有一項任務裡，兩件事分開交給 GPT-Ada 都能做完，要它按順序連著做就沒做成。都是 OpenAI 自己的測試，大多沒有公開；GPT-6.3 Astra 沒到 Critical 是從一個更強的模型推斷來的。系統卡還說，需要許可的時候，GPT-6.3 Astra 比 GPT-6.2 Astra 更容易不問就做。

<a name="weights"></a>

### 模型權重

- [SEAL: Self-Adapting Language Models](https://arxiv.org/abs/2506.10943v2)（[程式碼](https://github.com/Continual-Intelligence/SEAL)）：模型生成自己的微調資料，並保留權重更新。小型任務上有效益，但隨著更新累積，模型會遺忘。🧾 [證據記錄](receipts/seal.md)
- [Escaping Model Collapse via Synthetic Data Verification](https://arxiv.org/abs/2510.16657v3)：用驗證器篩過的自生成資料重新訓練，起初有幫助，隨後受限於驗證器能辨別的內容，效益趨於停滯，甚至可能逆轉。證據來自線性設定下的理論及一項小規模實驗。
- [Frontis-MA1 / OpenMLE](https://arxiv.org/abs/2607.28568v1)：訓練模型執行程式演化步驟，區分模型和框架各自的貢獻。訓練資料與評估基準相互隔離，這一點來自作者自述。
- [What Do Imperfect Verifiers Teach Models?](https://arxiv.org/abs/2612.10167v1)：先用一個會獎勵「帶標記的錯誤答案」的驗證器訓練，再用正確解答修復模型。兩條修復後的譜系在保留集上準確率相當（69% 和 70%），可一旦有偏的驗證器回來，它們再次鑽空子的頻率差別很大。任務是算術題，兩個模型家族。
- [Third Eye](https://arxiv.org/abs/2611.12988v1)：每次自我更新，都在當下打一次分、再做一次更新後再打一次分，篩選和打分用不同的題。當下看來最好的那次更新，立刻是 +0.02 分，下一次更新後變成 −1.76 分。模型規模 3–8B，兩個任務。
- Weight Space Labs · [Theta](https://weightspacelabs.ai/theta/)（[程式碼](https://github.com/weightspacelabs/theta)）：用來迭代模型的工具，不是自我改進的證據。它用 5 萬個開放權重模型訓練一個 VAE，把權重編碼成潛在向量，再透過凍結的解碼器以 Adam 最佳化潛在向量。在一個小型 CIFAR-10 CNN 上，Theta-200M（前 1,500 步固定潛在向量的範數）達到 66% 測試準確率的步數中位數為 2,822；直接對權重用 Adam，沿用 NiNo 論文的學習率要 7,934 步，調校學習率後要 5,804 步（10 個隨機種子）。但依作者註腳估算，Theta 這條路線約 2·10¹⁴ FLOPs，直接對權重用 Adam 約 2·10¹³。在小型 ViT 和 Higgs MLP 上，不加限制的潛在空間最佳化在三種規模的 Theta 下，步數加速比只有 0.97–1.24 倍。同等運算量下是否更強、能否讓下一輪改進更好，都還沒有證據。
- [R3 = RSI Freedom?](https://arxiv.org/abs/2612.35479v2)：同一個模型（Qwen3.8-27B）既解題，又改解題模型的權重，還改自己副本的權重，好讓自己更會改。三代下來，修復分數在用來挑選的那批工作階段上提高 56.8%，換新的隨機種子只提高 8.3%；在新種子下，前兩代還不如最初的編輯模型，第三代在 16 組配對裡贏了 9 組。一個只在小型控制任務上演化出來的編輯模型，讓一個 9B 模型在 490 道保留數學題上的準確率提高 2.24 個百分點，專門訓練數學的模型只帶來 0.82 個百分點，兩邊各只用一次權重修改。在只走一步的測試裡，演化過的編輯模型寫出的下一代也比原版寫出的略好（0.1824 對 0.1763），但隨機改一下就有 0.1719，而且用的還是當初挑出它的那 12 組工作階段。每個迴圈裡，挑選和打分用的是同一小批任務；作者也說，提升能不能在很多代裡持續累積，還沒有答案。

<a name="risk-and-governance"></a>

### 風險與治理

- [Your Agent May Misevolve](https://arxiv.org/abs/2509.26354v2)：研究代理在演化記憶、工具和工作流程時會出現什麼問題：安全表現下降，並出現新的漏洞。結論僅涵蓋作者選擇研究的演化途徑。
- Anthropic · [When AI Builds Itself](https://www.anthropic.com/institute/recursive-self-improvement)：實驗室自行報告有多少研發工作由模型完成，並指出遞迴式自我改進「並非必然」。數字來自內部且未經稽核；頁面也承認程式碼行數並不是完備的衡量指標。
- Google DeepMind · [Frontier Safety Framework update](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)：針對可能加速 AI 研發的模型增加能力等級，但未公布量化門檻。
- [SEABench](https://arxiv.org/abs/2609.35596v3)：在 48 個任務序列上，把會演化的代理和不演化的副本配對，追查後來的安全失敗是否源於早先的自我更新。演化後的代理在 720 次測試中失敗 316 次，未演化的副本一次也沒有。作者說明找到的軌跡不一定有代表性。
- Forecasting Research Institute · [How Close Is Recursive Self-Improvement?](https://forecastingresearch.org/research/recursive-self-improvement)：把公司披露、基準成績和預測整理成 18 個問題；一組模型給出的機率是，2027 年底前出現一個能力「快速增長年」的可能性約 36%，趨勢模型給出 12%。預測來自語言模型，作者也提醒，快速增長的一年不等於 RSI。
- Center for AI Safety · [Reckless Self-Improvement](https://arxiv.org/abs/2612.27214v2)（[程式碼](https://github.com/centerforaisafety/reckless-self-improvement)）：讓前沿模型在模擬場景裡主管 AI 開發，包括公司間競賽、掩蓋問題和挑選下一代模型，測它們願意接受多大風險。11 個主要模型都寧可接受不低於對手的 AI 接管風險，也不認輸，其中 4 個幾乎多大的風險都接受。當公司已經壓下內部對嚴重安全違規的警告時，11 個裡有 8 個在超過 74% 的情況下不承諾向外部通報；11 個都願意犧牲下一代模型的一部分安全性，換更快的能力提升。這些是受控模擬裡的選擇，不是觀察到的真實行為：競賽結果主要依賴一條主系統提示詞，裡面規定模型對公司負有受託責任；去掉這條後，那 4 個裡的 GPT 6.2 Sol 和 GPT 6.2 Astra 基本不再接受比對手更高的風險；行為場景由 LLM 評分，有幾個模型的許多回覆被服務商的過濾器攔下。
- Anthropic · [Piloting a speed limit on AI self-improvement](https://www.anthropic.com/news/piloting-a-speed-limit)：一次試點的報告：新的內部模型頭 14 天不能用來做能力研究。估計它的算力用量裡只有 0.3% 流向這類工作（95% 信賴區間 0.1% 到 1.1%），上一個模型頭 14 天是 12%（11% 到 14%）。員工要先聲明不會把它用在暫停的工作上，不確定的情況由一個小團隊裁定。有一條規則沒堅持下來：獲准的數學和科學研究，結果本不該進入訓練，但代理會接著用彼此的成果，公司無法可靠地查清來源，等待期結束後就取消了這條。只有一個模型，規則由公司自己寫、自己解釋，用量由代理分類，還有一些工具和受限專案沒有算進去。

<a name="related-lists"></a>

### 相關清單

- [LobeHub Awesome RSI](https://github.com/lobehub/awesome-rsi)：涵蓋面廣，包括模型層、執行框架層、多代理、具身智慧、安全和工具。
- [Harness RSI Atlas](https://github.com/LucasXinYu/harness-rsi)：利用可追溯的證據資料集，比較執行框架層的改進機制。
- [Awesome RSI, labelled](https://github.com/pinkbubblebubble/awesome-rsi)：給每個條目標註類型：RSI、改進器固定的自我改進，或支撐技術；另有一節工程文章。標籤是維護者的判斷，不是稽核。

<a name="make-your-own-receipt"></a>

## 製作自己的證據記錄

[用自己的資料測試一項修改](docs/your-first-receipt.md)提供了操作步驟：先定好什麼結果才值得保留修改，為兩個版本記錄相同的任務 ID，再執行：

```sh
python3 compare.py my-holdout.json
```

輸出會列出哪些任務由失敗轉為通過、哪些由通過轉為失敗，以及 `sign_test_p`：如果修改實際上沒有效果，出現這麼不對稱的變化有多常見。七個任務的結果發生變化，其中五項改善、兩項退步，這不足以說明修改有效。

<a name="how-entries-are-chosen"></a>

## 收錄標準

我們從這些地方找資料：

- **論文檢索：**在 [alphaXiv](https://www.alphaxiv.org/) 和 [Hugging Face Papers](https://huggingface.co/papers) 上按關鍵字和日期檢索，也看 [arXiv](https://arxiv.org/list/cs.AI/recent) 的新論文列表。Will Rice 整理的 [LLM Self-Improvement Papers](https://github.com/will-rice/llm-self-improvement-papers) 也是我們逐篇翻過的合集之一。
- **實驗室和第一線團隊的文章：**Anthropic、OpenAI、METR 等的工程部落格，以及真正在跑這類迴圈的人發的貼文。
- **程式碼：**GitHub 上的程式碼庫，作者以外也有人在用才收。
- **頻率：**每週一檢索 alphaXiv 和 Hugging Face 上過去七天的新論文；每月再過一遍過去 30 天討論最多的論文。

論文清單收的是發表了什麼。這份清單只收過了下面這道門檻的來源，而且每一條都寫明證據到哪裡為止。

- **範圍：**聲稱、檢驗或支撐 AI 系統改進自身答案、程式、執行框架、權重或改進程式的工作，以及這類迴圈所依賴的評測和多代理工具。
- **論文**連結到帶版本號的 arXiv 網址，每一行都寫明論文的證據到哪裡為止。
- **程式碼庫**要有作者以外的人在用。沒有授權檔案的程式碼庫，會在條目裡註明。
- **文章和貼文**連結到作者本人的原文，引用的數字和原文一致。
- **證據記錄**的數字都引自原始資料，並寫明誰查證過。記錄缺了某一節，或者表格和檔案對不上，[檢查腳本](receipts.py)都會讓建置失敗。
- 熱度從來不是收錄的理由。連結[每週檢查一次](.github/workflows/links.yml)。條目最近一次通讀是 2026-12-10。

完整標準見[貢獻指南](CONTRIBUTING.md)。

<a name="contributing"></a>

## 貢獻

歡迎指正和新增證據記錄，也歡迎提交負面結果或尚無定論的結果。請先參考[證據記錄範本](receipts/TEMPLATE.md)和[貢獻指南](CONTRIBUTING.md)，然後執行：

```sh
python3 receipts.py lint && python3 receipts.py ledger && python3 -m unittest discover
```

<a name="license"></a>

## 授權條款

本儲存庫的原創檔案採用 [MIT 授權條款](LICENSE)，連結指向的作品遵循各自的授權條款。
