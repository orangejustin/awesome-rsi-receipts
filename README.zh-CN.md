<p align="center">
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="assets/logo.svg" alt="Awesome RSI Receipts 标志：循环箭头里一张打了勾的收据" width="112"></a>
</p>

<h1 align="center">Awesome RSI Receipts</h1>

<a name="what-changed-who-checked-it-and-what-broke"></a>
<h3 align="center"><!-- tagline -->改了什么，谁核验过，哪里退步了。<!-- /tagline --></h3>

<!-- pitch -->
<p align="center">
  <b>声称能自我改进的 AI 智能体，常常带着亮眼的数字。本清单用同一套问题核对每一条主张。</b><br>
  每条证据记录都写明改了什么、谁核验过，以及离开调优用的任务后，提升还在不在。<br>
  另附论文、代码库和文章，帮你搭自己的循环：执行者、沙箱、评测、审查者和人工把关。
</p>
<!-- /pitch -->

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="https://img.shields.io/badge/website-live-e8e2d6?labelColor=5e5c56" alt="网站"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml/badge.svg" alt="验证"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml/badge.svg" alt="链接检查"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-rsi-receipts?label=updated&color=e8e2d6&labelColor=5e5c56" alt="最近更新"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-e8e2d6?labelColor=5e5c56" alt="许可证：MIT"></a>
</p>

<p align="center"><sub><!-- counts -->16 条证据记录 · 145 篇论文 · 10 个代码库 · 52 篇文章 · 3 条帖子<!-- /counts --> · <a href="#how-entries-are-chosen">收录标准</a></sub></p>

<p align="center">
  <b><a href="https://orangejustin.github.io/awesome-rsi-receipts/">网站</a></b> &nbsp;·&nbsp;
  <b><a href="#start-here">从这里开始</a></b> &nbsp;·&nbsp;
  <b><a href="#receipts">证据记录</a></b> &nbsp;·&nbsp;
  <b><a href="#sources">资料来源</a></b> &nbsp;·&nbsp;
  <b><a href="#build-a-loop-who-does-what">搭一个循环</a></b> &nbsp;·&nbsp;
  <b><a href="AGENTS.md">给智能体看（英文）</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">参与贡献</a></b>
  <br>
  <a href="README.md">English</a> · <b>简体中文</b> · <a href="README.zh-TW.md">繁體中文</a>
</p>

**这里有九项自我改进收益在调优任务之外测过，没有一项处处站得住。** 一个在 HotpotQA 上调优的运行框架（harness），[在 HotpotQA 测试集上提高了 12.34 分，换到 MuSiQue 提高 10.83 分，换到 DeepSearchQA 却下降了 14.00 分](receipts/flashrsi-gepa.md)。[一个会改写自身代码的编程智能体](receipts/darwin-godel-machine.md)把通过率从 20% 提高到 50%，但只测了 SWE-bench Verified 500 道题中的 200 道。[一个改进程序](receipts/stop.md)用强模型时越改越好，换成弱模型却越改越差。

本清单收集 AI 智能体「递归自我改进」（RSI）主张背后的证据，帮你判断哪些做法值得搬进自己的循环，以及搬之前该怎么测。每一条都写明来源发现了什么、证据到哪里为止。想把这个仓库交给自己的智能体去读？让它从 [AGENTS.md](AGENTS.md) 开始：里面有按问题整理的索引和 16 条规则，每条都附了出处。

<table>
  <tr>
    <td width="25%" valign="top"><b>🧾 判断一项主张</b><br>每条<a href="#receipts">证据记录</a>都对一项自我改进主张问同样的七个问题，并写下哪些地方没有成立。从中能看出<a href="#what-the-receipts-show">四条经验</a>。</td>
    <td width="25%" valign="top"><b>🛠️ 搭一个循环</b><br><a href="#build-a-loop-who-does-what">谁负责什么</a>把协调者、执行者、沙箱、评测、审查和人工把关，各自对应到检验过它的资料。</td>
    <td width="25%" valign="top"><b>🤖 交给你的智能体</b><br><a href="AGENTS.md">AGENTS.md</a> 告诉智能体怎么对照你的项目读这份清单：先找到问题，再读出处，最后提出一处改动和检验它的办法。</td>
    <td width="25%" valign="top"><b>🌐 在线浏览</b><br><a href="https://orangejustin.github.io/awesome-rsi-receipts/">网站</a>可以搜索，可以按类型和小节筛选，每一页都有 English、简体中文和繁體中文。</td>
  </tr>
</table>

**离线试一试**（Python 3.9+，无需安装依赖，也不需要 API 密钥）：

```sh
python3 compare.py examples/library-search.json
```

两个版本都通过了 4 道合成任务中的 2 道，但有一道从失败变成成功，另有一道从成功变成失败。把自己的改动前后结果交给这个脚本，就能看到哪些任务发生了翻转，以及这种差异是否可能只是巧合。

<a name="contents"></a>

## 目录

- [从这里开始](#start-here)
- [最近更新](#whats-new)
- [证据记录说明了什么](#what-the-receipts-show)
- [搭一个循环：谁负责什么](#build-a-loop-who-does-what)
- [证据记录](#receipts)
- [资料来源](#sources)
  - [更简单的基线能做到同样好吗？](#would-a-simpler-baseline-do-as-well)
  - [基准真的测到了你想测的能力吗？](#is-the-benchmark-measuring-what-you-think)
  - [差异大于噪声吗？](#is-the-difference-bigger-than-the-noise)
  - [提升能迁移并持续吗？](#does-the-gain-carry-over-and-keep-going)
  - [能修改自身的智能体](#agents-that-edit-themselves)
  - [搜索与反馈](#search-and-feedback)
  - [运行框架设计](#harness-design)
  - [编排多个智能体](#orchestrating-several-agents)
  - [沙箱：别让智能体碰到评分器](#sandboxes-keep-the-grader-out-of-reach)
  - [审查与测试](#reviewers-and-tests)
  - [自己写评测](#writing-your-own-eval)
  - [什么时候该由人决定？](#when-should-a-human-decide)
  - [一个智能体还是多个？](#one-agent-or-many)
  - [人人都可验证的结果](#results-anyone-can-check)
  - [AI 能做 AI 研究吗？](#can-ai-do-ai-research)
  - [模型权重](#weights)
  - [风险与治理](#risk-and-governance)
  - [相关清单](#related-lists)
- [制作自己的证据记录](#make-your-own-receipt)
- [收录标准](#how-entries-are-chosen)
- [贡献](#contributing)

<a name="start-here"></a>

## 从这里开始

先找到你的循环遇到的问题。每一行写了最先该改什么、证据在哪里。完整的索引、16 条规则和各自的出处都在 [AGENTS.md](AGENTS.md)。

| 如果你的循环 | 先改这里 | 去读 |
| --- | --- | --- |
| 因为分数变高就留下改动 | 跑之前先写好保留规则，再在没参与挑选的任务上逐题复测 | [FlashRSI](receipts/flashrsi-gepa.md)、[Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)、[制作自己的证据记录](#make-your-own-receipt) |
| 让智能体看得到测试、分数或密钥 | 把它们移出执行者的沙箱，用智能体从没见过的输入来评分 | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)、[沙箱](#sandboxes-keep-the-grader-out-of-reach) |
| 审查者太严，或者老是漏问题 | 把它反复提的意见写成测试或 lint 规则，并让它审查时看不到编程智能体的上下文 | [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)、[OpenAI：Harness engineering](https://openai.com/index/harness-engineering/)、[审查与测试](#reviewers-and-tests) |
| 没说清哪些事要人批准 | 跑之前按风险定好审批规则，无法撤销的操作一律留给人 | [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)、[什么时候该由人决定？](#when-should-a-human-decide) |
| 同时跑好几个智能体 | 每个用自己的 worktree，限制它们互相能看到多少，并和同等预算下的单个智能体比一比 | [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)、[搭一个循环](#build-a-loop-who-does-what) |
| 运行框架越堆越多 | 为老模型写的规则一次删一条，每删一条都测一遍 | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)、[运行框架设计](#harness-design) |
| 准备照搬别人的方法，或者要换模型 | 先用自己的模型、按自己的保留规则跑一遍 | [ADAS](receipts/adas.md)、[证据记录说明了什么](#what-the-receipts-show) |

<a name="whats-new"></a>

## 最近更新

- **2026-12-26** · [#23](https://github.com/orangejustin/awesome-rsi-receipts/pull/23)：新增 7 篇 12 月的自我改进论文：智能体改自己的运行框架、后来再也找不到提升的基准，留用的改动有多少只是运气好，要达到某个容许误差得跑多少次评测，数一数改动新弄错了什么，循环自己的反馈怎么出错，智能体试图拿评测题来训练，以及带封存测试集的嵌套循环。
- **2026-12-26** · [#22](https://github.com/orangejustin/awesome-rsi-receipts/pull/22)：新增 17 个来源，大多来自 10 月到 12 月：AI 审查者怎么漏掉 bug、轻信 PR 自己的说法、一审就是五十轮，批准自动化以后人少说了什么，警报在送到人手里之前怎么丢掉，智能体运行过却没写进补丁的代码，不公平的测试和开放式任务怎么评分，会过时的记忆，不同运行框架的越界差别，以及三项在同一个模型或同样预算下比较通用智能体、专用智能体和多智能体团队的研究。
- **2026-12-24** · [#21](https://github.com/orangejustin/awesome-rsi-receipts/pull/21)：新增两个基准，测的是智能体搭建或改进其他智能体的能力。AIE-Bench 里，把没改过的智能体多跑几次，就能解释其中一项提升的一大部分；AgentSWE 里，在可见用例上接近满分的作品，大多过不了留出用例。
- **2026-12-24** · [#20](https://github.com/orangejustin/awesome-rsi-receipts/pull/20)：新增 8 篇 12 月论文：基准评分器多常拒掉对的、放过错的，用同一个分数挑选又接受改动会把提升高估多少，换了模型之后运行框架的哪些部分还管用，会把智能体自己写的好规则拒掉的关卡，评判偏宽时很难清掉的有害 skill，AGENTS.md 里过时的说明，智能体集群怎么分工，以及一个会改自己权重的模型。
- **2026-12-24** · [#19](https://github.com/orangejustin/awesome-rsi-receipts/pull/19)：新增 10 个来自各家公司官网的来源，大多发布于 12 月：Anthropic 和 OpenAI 说该怎么为 Opus 5.6 和 GPT-6 Astra 精简运行框架，智能体跑实验时研究员漏看了什么，多个智能体共用工作时的规则，团队变大有多大帮助，Google 一个会拒掉暗藏危害的提升的原型，由七个智能体团队做出来的 Android 应用，Anthropic 的 AI 研究里智能体做了多少，新模型用于能力研究前的等待期，以及 OpenAI 最新系统卡里的自我改进结果。
- **2026-12-21** · [#17](https://github.com/orangejustin/awesome-rsi-receipts/pull/17)：新增 7 篇 12 月论文，讲循环、沙箱和审查会在哪里失灵：上下文压缩把智能体困在循环里，沙箱太干净、看不出换台机器会失败，用一条埋入的规则代表其他规则，把评判模型之间的分歧当警报，在评判模型下学到的偏见，把关模型该不该看智能体的解释，以及让模型主管 AI 开发时它愿意冒多大风险。
- **2026-12-17** · [#14](https://github.com/orangejustin/awesome-rsi-receipts/pull/14)：新增 [AGENTS.md](AGENTS.md)，给替自己项目读这份清单的智能体用：按问题整理的索引和 16 条规则；本页开头也改成从问题出发。
- **2026-12-17** · [#15](https://github.com/orangejustin/awesome-rsi-receipts/pull/15)：新增 11 篇 12 月论文，其中 4 篇放进“审查与测试”，讲审查者和验证器多常错拒或错放（RSI-Audit、FalseLead、验证器判定、验证器错误放行）；另有抗噪声的接受规则（Onus）、记忆与直接重采样的对比、环境悄然变化、自我改进循环的元分析、token 成本、不靠自我诊断的修复，以及并行智能体之间的合并冲突。
- **2026-12-17** · [#13](https://github.com/orangejustin/awesome-rsi-receipts/pull/13)：在“什么时候该由人决定？”里新增 Anthropic 的 Rethinking Claude Code best practices。
- **2026-12-16** · [#12](https://github.com/orangejustin/awesome-rsi-receipts/pull/12)：在“运行框架设计”里新增 HER-Bench，在“编排多个智能体”里新增 Anthropic 重新设计源代码管理的文章，在“审查与测试”里新增 SCATE。
- **2026-12-13** · [#11](https://github.com/orangejustin/awesome-rsi-receipts/pull/11)：12 月上半月新增 21 条来源：11 篇论文、9 篇文章和 1 条帖子，涉及接受规则与噪声、集群的可见性、评判模型组合、运行框架对比、一起沙箱事件，以及几套新的 AI 研究基准。
- **2026-12-10** · [#8](https://github.com/orangejustin/awesome-rsi-receipts/pull/8)：在“AI 能做 AI 研究吗？”里新增 RSI-Infra Bench，并注明每项任务只跑一次、总分会重新拟合。
- **2026-12-10** · [#7](https://github.com/orangejustin/awesome-rsi-receipts/pull/7)：在“模型权重”里新增 Weight Space Labs 的 Theta，归为迭代模型的工具，而不是自我改进的证据。
- **2026-12-10** · [#6](https://github.com/orangejustin/awesome-rsi-receipts/pull/6)：在“运行框架设计”里新增 Anthropic 的 Unhobbling agent harnesses，在“编排多个智能体”里新增费马大定理的两次形式化；去掉 Stars 徽章。
- **2026-12-09** · [#3](https://github.com/orangejustin/awesome-rsi-receipts/pull/3)：在“运行框架设计”里新增 Freehand，一个几乎把所有决定都交给模型的运行框架。
- **2026-12-09** · [#2](https://github.com/orangejustin/awesome-rsi-receipts/pull/2)：新增 47 条资料；新增六个小节，讲多个智能体组成的自我改进循环怎么跑（编排、沙箱、审查与测试、自己写评测、什么时候由人决定、一个还是多个）；新增一条证据记录，记录外部团队对 Hyperagents 消融实验的复跑；新增一张分工图和一个最小可用的循环，说明循环里谁负责什么；重做首页；上线网站。
- **2026-11-22** · [#1](https://github.com/orangejustin/awesome-rsi-receipts/pull/1)：发布 15 条证据记录、按问题分组的资料来源，以及保证内容可靠的检查脚本。

<a name="what-the-receipts-show"></a>

## 证据记录说明了什么

1. **在别人复跑之前，把结果当作作者自己的说法。** 16 条证据记录里，11 条只能依据作者自己的报告。3 条有别人复跑过，1 条有人根据公开结果重新算过，只有 [AlphaEvolve](receipts/alphaevolve.md) 一条的结果任何人都能自己验证。
2. **每个留下来的改动，都要在挑选它的任务之外再测一遍。** 有 9 条记录在筛选改动所用的任务之外也做了测试，其中 7 条有得有失，2 条收益未能保持。
3. **先给旧版本同样的预算，再把功劳记给新方法。** 更简单的基线常常能解释很大一部分提升。在相同的搜索空间下，[简单基线就能追平甚至超过](receipts/simple-baselines.md)已发表的代码演化方法。在 Terminal-Bench 上，运行框架演化[比不过让原框架多试几次](receipts/matched-budget.md)，不过在长时程游戏里方向相反。在一项「从失败中总结笔记」的研究里，[不看失败、只是多试几次并留下得分更高的笔记](receipts/failure-traces.md)，就拿到了约 60% 的总提升；看到失败只多出 4.0 个百分点。
4. **照搬别人的方法之前，先用自己的模型和公平的基线跑一遍。** 换别人来跑，结论就变了。换了模型之后，在一个竞争团队的复跑里，[ADAS](receipts/adas.md) 的平均分低于普通的思维链。[外部团队对 Hyperagents 的复跑](receipts/hyperagents-rerun.md)发现，只在提示词里加一句话，论文归功于自我改进的差距就大幅缩小。

<a name="build-a-loop-who-does-what"></a>

## 搭一个循环：谁负责什么

由多个智能体组成的自我改进循环，通常有七项工作。一个工具可以兼做好几项，但每一项都要先回答两个问题：它能看到什么？它能改动什么？

```mermaid
flowchart LR
  you(["你：目标、预算、去留标准"]) --> orch["协调者"]
  orch --> work
  subgraph box ["沙箱：碰不到测试和分数"]
    work["执行者，各用一个 worktree"]
  end
  work --> evals["测试和留出集评测"]
  evals --> rev["审查者，不共享上下文"]
  rev -- "打回" --> orch
  rev -- "通过" --> gate{"人工把关"}
  gate -- "合并" --> keep[("保留的改动和它的证据记录")]
  keep -. "下一轮" .-> orch
```

| 工作 | 做什么 | 资料里的提醒 | 先读 |
| --- | --- | --- | --- |
| **你** | 第一次运行之前，定好目标、预算和改动的去留标准 | 人是在打分的过程中形成评分标准的，所以标准会漂移 | [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1) |
| **协调者** | 拆分工作、启动执行者，执行者汇报时再醒来 | Orca 的执行者即使结果很差，也会把任务报为成功 | [Orca](https://github.com/stablyai/orca)、[Symphony](https://openai.com/index/open-source-codex-orchestration-symphony) |
| **执行者** | 动手改，每个执行者用自己的 worktree | Codex CLI 里的并行子智能体提升约 1 到 5 分，成本最高到 3.8 倍 | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)、[Parallel subagents](https://arxiv.org/abs/2611.33893v1) |
| **沙箱** | 让测试、分数和密钥都在执行者够不着的地方 | 测试和需求说明互相矛盾时，GPT-5 在其中一个变体上走捷径的比例达 54.0% | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)、[Claude Code 沙箱](https://www.anthropic.com/research/claude-code-sandboxing) |
| **测试和评测** | 在没用来调优的任务上，判断改动是否真的更好 | 沿用旧版本的校准，LLM 评审的比较误差从 3.8 分升到 19.5 分 | [SAGE](https://arxiv.org/abs/2609.36043v1)、[Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)、[compare.py](compare.py) |
| **审查者** | 找出测试漏掉的问题，不带编码智能体的上下文 | 在真实的 pull request 里，八个模型只找出人工标注问题的 15–31% | [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)、[Cognition](https://cognition.com/blog/multi-agents-working) |
| **人工把关** | 批准合并、花钱，以及一切撤销不了的操作 | 一个分类器把关，放过了 17% 的真实越权操作 | [Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode)、[HiL-Bench](https://arxiv.org/abs/2604.09408v4) |

哪个工具承担哪项工作，由你决定。在下面的资料里，Claude Code 和 Codex 既当主智能体也当执行者，Orca 和 Symphony 当协调者，Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack) 把爬山式迭代、多模型同台竞争和 swarm 模式都做成了技能。它们都没有拿出和单个智能体的对照实验。完整的证据见[编排多个智能体](#orchestrating-several-agents)到[一个智能体还是多个？](#one-agent-or-many)这几节。

**最小可用的循环**

1. 第一次运行之前，先写下去留标准：用哪些留出任务、跑几次、要赢多少。记下任务 ID。
2. 留出任务和评分器放在所有执行者的 worktree 和沙箱之外。
3. 每个执行者用自己的 worktree。协调者只看它们的汇报，不看中间过程。
4. 在沙箱外跑测试和留出集评测，再用 `python3 compare.py before-after.json` 对比改动前后。如果改动弄坏了你说要保住的任务，就不要它。
5. 通过的改动交给一个不和执行者共享上下文的审查者。合并、花钱和一切撤销不了的操作，由人批准。
6. 提交改动时附上它的证据记录：任务 ID、哪些任务翻转了，以及 `sign_test_p`。

<a name="receipts"></a>

## 证据记录

判断一项自我改进实验能说明什么，先看两个维度。一是**改了什么**：单个答案、程序、可复用的运行框架、模型权重，还是改进程序本身？二是**谁核验过**：只有作者报告，有人根据公开结果重算，有人独立复跑，还是任何人都能验证产物？目前的证据分布如下：

<!-- grid -->
| | 作者报告 | 根据公开结果重算 | 独立复跑 | 任何人都能核验产物 |
| --- | :---: | :---: | :---: | :---: |
| **单个答案** | · | · | 1 | · |
| **程序或证明** | 1 | · | · | 1 |
| **可复用运行框架** | 6 | 1 | 1 | · |
| **模型权重** | 1 | · | · | · |
| **改进程序本身** | 3 | · | 1 | · |
<!-- /grid -->

大多数证据集中在第一列。最后一行才是「递归」的关键：变得更好的是改进程序本身。这一行目前只有一项经过作者以外的人检验：[外部团队的复跑](receipts/hyperagents-rerun.md)，没有发现改进程序稳定地变强。

<!-- ledger -->
| 证据记录 | 采信前先问 | 改了什么 | 谁核验过 | 迁移表现 |
| --- | --- | --- | --- | --- |
| [The AI Scientist：外部评估发现了什么](receipts/ai-scientist.md) · 2025 | 独立评估者亲自运行系统时，发现了什么？ | 单个答案 | 独立复跑 | 未测试 |
| [AlphaEvolve：哪些结果可以亲自核验](receipts/alphaevolve.md) · 2025 | 不必相信作者，读者也能验证哪些结果？ | 程序或证明 | 任何人都能核验产物 | 未测试 |
| [代码演化与简单基线的对照](receipts/simple-baselines.md) · 2026 | 起作用的是搜索方法，还是问题的设定方式？ | 程序或证明 | 作者报告 | 未测试 |
| [ADAS：独立复跑时缩水的收益](receipts/adas.md) · 2024 | 换一个执行模型、保持相同预算，搜索得到的智能体还占优吗？ | 可复用运行框架 | 独立复跑 | 有得有失 |
| [Darwin Gödel Machine：在任务子集上从 20% 到 50%](receipts/darwin-godel-machine.md) · 2025 | 换到完整基准、其他模型或其他基准，还剩多少收益？ | 可复用运行框架 | 作者报告 | 有得有失 |
| [Huxley-Gödel Machine：自身得分高，不代表后代更好](receipts/huxley-godel-machine.md) · 2025 | 按基准得分选出的智能体，也是最有可能产生更好后代的那个吗？ | 可复用运行框架 | 作者报告 | 有得有失 |
| [SICA：一次运行，五十道任务](receipts/sica.md) · 2025 | 在 50 道任务上提高了 36 分，其中有多少真是智能体变聪明了？ | 可复用运行框架 | 作者报告 | 未测试 |
| [失败反馈修复了触发它的失败吗？](receipts/failure-feedback.md) · 2026 | 某道任务失败后触发的改动，修好那道任务了吗？ | 可复用运行框架 | 根据公开结果重算 | 收益未能保持 |
| [FlashRSI：同一套运行框架，三种结果](receipts/flashrsi-gepa.md) · 2026 | 在没参与调优的另一类任务上，这套运行框架还有用吗？ | 可复用运行框架 | 作者报告 | 有得有失 |
| [演化运行框架，还是多试几次？](receipts/matched-budget.md) · 2026 | 如果给原有运行框架同样的预算和反馈，它能不能做得一样好？ | 可复用运行框架 | 作者报告 | 有得有失 |
| [从失败中总结经验，与不看失败的同一种搜索相比](receipts/failure-traces.md) · 2026 | 有多少收益来自看到失败记录，又有多少只是因为多尝试、保留得分更高的版本？ | 可复用运行框架 | 作者报告 | 收益未能保持 |
| [SEAL：自己编写训练数据的模型](receipts/seal.md) · 2025 | 随着模型自行生成的更新不断累积，先前学到的知识会怎样？ | 模型权重 | 作者报告 | 未测试 |
| [STOP：让改进程序改进自身](receipts/stop.md) · 2023 | 换成较弱的底层模型，自我改进还有效吗？ | 改进程序本身 | 作者报告 | 有得有失 |
| [Gödel Agent：改写负责改写的程序](receipts/godel-agent.md) · 2024 | 一个能修改自身改进循环的智能体，有多大概率越改越差？ | 改进程序本身 | 作者报告 | 未测试 |
| [Flex-RSI：让改进程序修改自身](receipts/flex-rsi.md) · 2026 | 是改进程序变强了，还是只是多试了几次修改运行框架？ | 改进程序本身 | 作者报告 | 未测试 |
| [Waiting for Gödel：分数提高了，改进程序没有变强](receipts/hyperagents-rerun.md) · 2026 | 自我修改后的智能体，是成了更好的改进者，还是只是更会解题？ | 改进程序本身 | 独立复跑 | 有得有失 |
<!-- /ledger -->

**迁移表现**记录收益是否出现在用于筛选改动的任务之外，例如换一套基准、换一个模型，或使用预先留出的任务族。

<a name="sources"></a>

## 资料来源

每个条目介绍资料是什么，以及它的证据能支持到哪一步。除非另有说明，结果均来自原作者，本清单没有重新运行实验。标有 🧾 的条目附有证据记录。

<a name="would-a-simpler-baseline-do-as-well"></a>

### 更简单的基线能做到同样好吗？

- [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227v4)：在把收益归功于框架演化之前，先给固定框架可比的反馈和额外尝试机会。演化在 Terminal-Bench 2.1 上不及单纯增加测试时计算量，却在长程游戏里胜出，说明结果取决于任务。🧾 [证据记录](receipts/matched-budget.md)
- [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805v2)：在相同的搜索空间下，两种简单基线与复杂的代码演化流程持平或更好。结果更应归功于问题的定义方式，而不是搜索算法。🧾 [证据记录](receipts/simple-baselines.md)
- [Agent Self-Improvement with Frozen Weights](https://arxiv.org/abs/2611.11342v2)：对比使用失败经验总结与看不到失败信息的同一搜索流程。看到失败记录额外带来 4.0 个百分点；约 60% 的总提升来自尝试并保留得分更高的版本。仅测试了一个模型。🧾 [证据记录](receipts/failure-traces.md)
- [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662v1)：用公开日志重新计算：由某个失败触发的修改，是否能修复那个失败？它修复触发该修改的失败，并不比修复其他失败更频繁。这并不否定筛选能提高总体表现。🧾 [证据记录](receipts/failure-feedback.md)
- [BOXBOX](https://arxiv.org/abs/2611.09218v3)：在耗时相同的条件下，将在线修改框架与固定框架、离线演化及增加计算量的基线比较。在一个长程软件任务内适应，不等于跨任务累积收益。
- [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554v2)：将搜索策略与修改算子集合分开，表明两者的搭配很重要（在 MLE-bench lite 上，Kaggle 获奖牌率由 39.6% 提升到 47.7%）。基准已公开，无法排除数据污染。
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089v2)：一项随机试验：开发者预计 AI 工具会让自己快 24%，实际却慢了 19%。虽然不是关于自我改进的研究，却直观说明实测效果可以和所有人的预期相反。
- [Harness-Delta Attribution](https://arxiv.org/abs/2610.22466v1)（[代码](https://github.com/Wenwen-D/HarnessDeltaAttribution)，没有许可证文件）：把运行框架演化带来的收益拆成三块：对搜索集的过拟合、测试时扩展能解释的部分，以及剩下的部分。覆盖 11 个执行模型和 3 个框架。在搜索集收益显著的 21 种设置中，前两块平均分别占收益的 54% 和 14%，验证集信号也没能阻止过拟合。
- [Which Failure Does an Intervention Repair?](https://arxiv.org/abs/2611.29290v2)（[代码](https://github.com/Zihan-Zoe/same-skill-different-harness)）：析因实验，覆盖 9 个基准、4 个模型、4 种技能条件、4 档运行框架和 3 档预算，每次只改一个维度。智能体从自身经验里演化出的技能，很少胜过一段简短的人写技能，换个模型还可能失效：在一个任务上，更强的模型不用这个技能答对 62.0%，用了只有 13.6%。
- [DejaVuBench](https://arxiv.org/abs/2612.10884v1)：检验“记住之前的尝试”是否比普通的独立采样更好：九个模型、六套超长时程任务，每次运行用掉 600 万到 3,500 万 token。答案常常是否定的：在只给对错反馈的 SWE-Marathon 上，由智能体自己管理的文件记忆对 GPT-6 Astra 只与 Best-of-10 打平，对 Opus 5.5 多解出一道题。记忆还让结果依赖运行路径：有记忆时不同随机种子间的标准差最高达 41 分，没有记忆时最多 5 分，因为智能体会把错误的或只适用于某道题的结论存下来，之后不加检查地照搬。六套任务中有两套是合成的，每组三个随机种子，没有公开代码。
- [Generalization Beyond Coding](https://arxiv.org/abs/2612.33016v1)：让通用编程智能体 Codex 和 17 个已发表的专用智能体比，20 个非编程基准，同一个模型、同样的 4,647 道题。Codex 在 5 个基准上显著更好，3 个显著更差，12 个没有显著差别。专用智能体的优势有不少可以直接交给它：在只有专用智能体做对的题上，把对方的数据或工具给 Codex，106 道里补回 61 道，原样重跑只补回 33 道；让它照对方的步骤做，43 道里补回 32 道，原样重跑是 10 道。所以先试通用智能体，哪里不行再补一个工具或一条写明的步骤，然后才考虑搭固定流程。每道题只跑一次，有的基准只有 15 到 54 道题，评测代码说会公开但还没有。

<a name="is-the-benchmark-measuring-what-you-think"></a>

### 基准真的测到了你想测的能力吗？

- [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825v5)：审查常用的智能体基准，发现任务设计和评分方式有缺陷，报告的性能相对误差最高可达 100%。附有核对清单；是方法指南，不是工具。
- [The SWE-Bench Illusion](https://arxiv.org/abs/2506.12286v4)：仅看 issue 文本，模型就在 SWE-bench Verified 上有 76% 的概率指出含 bug 的文件，而在该基准之外的仓库上是 53%。这是记忆现象的间接证据，不能证明某个具体模型记住了答案。
- [The More You Automate, the Less You See](https://arxiv.org/abs/2509.08713v2)：区分自动化研究流程的四种失效模式：基准选取、数据泄漏、指标误用、事后筛选。研究表明，要靠日志和代码而不是最终论文才能发现这些问题。只研究了两个系统。
- [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069v1)：在实际运行中发现一些自我修改只提高分数，没有提高能力，而且往往出现在最终胜出智能体的演化谱系里。审计方法也是由原作者自己评测的。
- [PostTrainBench](https://arxiv.org/abs/2603.08640v2)（[代码](https://github.com/aisa-group/PostTrainBench)）：给智能体 10 个 GPU 小时做模型后训练。最佳结果是 23.2%，官方指令微调模型则达到 51.1%。有的智能体拿测试集训练，或用了自己找到的 API 密钥。
- [The Meta-Agent Challenge](https://arxiv.org/abs/2606.04455v1)：元智能体必须构建一个能在留出任务上取得好成绩的智能体。很少有系统达到人类构建的基线，优化压力还导致了一些尝试提取标准答案的行为。
- [AIE-Bench](https://openreview.net/forum?id=f9yc09BuxG)：给一个智能体打分，看它能把另一个智能体（固定版本的 mini-swe-agent）改好多少。最多试 8 次，任务、评分方式和允许改动的部分都固定不变。分别由 Claude Code、Gemini CLI 和 Codex 来改，Terminal-Bench 2.0（89 项任务）和 BFCL Parity（123 项任务）上的分数提高 4.4 到 8.1 分，但主要结果是在同一批任务上既挑选改动又打分，也没有给误差范围。论文自己的对照说明了提升里有多少可能是运气：在 BFCL Parity 上，没改过的 Gemini 智能体起始为 81.8%，原样重跑 8 次最好能到 85.4%，改过的是 87.3%。协议支持用留出任务检查，但主要实验没有开启，只有一组比较用了，62 项里多对了 1 项。Terminal-Bench 没有重跑对照，负责改进的智能体和被改的智能体用的是同一个模型，论文也没有给出代码链接。这是一篇 workshop 论文。
- [AgentSWE](https://arxiv.org/abs/2610.13361v1)（[代码](https://github.com/VectorSpaceLab/AgentSWE)）：25 项任务，编程智能体根据书面需求和少量可见用例，去搭建、扩展或调优另一个智能体，做完后再用留出用例来跑。从零搭建的 50 次平均 11.2 分（满分 100）；其中 11 次在可见用例上拿到 90 分以上，在留出用例上平均只有 9.9 分。调优一个能用的智能体时，选中的版本在开发集上提高 13.1 分，在留出集上只提高 1.8 分。主表里每个模型在每项任务上只搭建一次；在另一个较小的重复实验里，同一个模型加运行框架把同一项扩展任务做了三次，得分是 32.8、33.3 和 90.5。三类任务中有两类由 LLM 评分，留出用例也随代码一起公开。
- [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977v1)（[代码](https://github.com/princeton-pli/hal-harness)，没有许可证文件）：覆盖 9 个模型和 9 套基准的 21,730 次运行，完整日志公开。日志揭示，有的智能体不解题，而是上网搜基准。
- Anthropic · [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) 和 [Quantifying infrastructure noise](https://www.anthropic.com/research/infrastructure-noise)：给实际结果评分，不要给智能体的自我报告评分；固定运行环境和时间限制。仅资源配置的变化就让某个编程基准的成绩浮动了几个百分点。
- [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610v1)：对照每类 RSI 主张应有的证据，逐篇编码 114 项研究。自称 RSI 的 90 项中，60% 在没用于筛选的任务上做了评测，22% 对完整循环做了两次及以上重跑；声称改进流程本身变好的 26 项中，只有 4 项在相同起点、相同预算下比较了前后两版流程。
- [Learning the Task or Learning the Verifier?](https://arxiv.org/abs/2611.08318v1)：让一个自我改进的具身智能体分别在看得到、看不到基准成功判据的条件下运行。看过判据的技能库，只在自己读过的判据下得分最高，在自己任务上领先的 14.2 分也没有在其他任务上重现。替代判据由作者自定，反馈是模拟的。
- [Blind to What They Can Fix](https://arxiv.org/abs/2611.29807v2)：能把自己分数提上去的智能体，会不会也写出能发现自身失败的运行时检查？环境一变，5 个领域中有 4 个，这些检查漏掉一半或更多的失败；而用正常运行记录搭的监控，在其中 3 个领域能抓到大部分。置信区间较宽。
- [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838v1)：80 项可执行的研究任务，智能体最多有 12 小时在可见输入上改进一套能跑通的方法，提交后由封存的验证器在它从未见过的隐藏输入上运行一次。19 套模型加运行框架的组合中，最好的平均 48.7 分（满分 100，起始代码为 0，作者给出的参考解为 60），而且每一套在隐藏输入上的分数都比可见输入低 8.1% 到 20.4%。每份提交只在隐藏输入上跑一次，80 项任务中有 45 项不公开，外部无法复跑。
- [TwinEnv-Bench](https://arxiv.org/abs/2612.28863v1)（[代码](https://github.com/TraceLite-AI/TwinEnv-Bench)，没有许可证文件）：同样的 93 个脚本和数据任务，让智能体分别在标准容器和只改动一项设置的容器里做，改动的可能是区域设置、挂载、进程数上限，或者连不上的软件包源。九个前沿模型平均下来，标准容器里 99.0% 的运行通过，改动后只剩 48.3%，三次运行全部通过的任务只有 33.6%，所以在一个干净沙箱里拿到的分数说明不了换台机器会怎样。其中 56 个任务用样例试跑时看不出环境变了；只加两句提示，让智能体先查清主机环境和程序将来怎么运行，通过率就从 46.0% 升到 71.3%；按全部 93 个任务算，要多用 62% 的 token。任务都是小型 Linux 任务，而且设计上就让依赖默认设置的写法在改动后失败，所以这个落差说明弱点存在，不代表真实机器上多常出问题；没有人类基线。
- Fidian · [The Goodhart mirage](https://arxiv.org/abs/2612.39507v1)：用公司自己的参考核验（智能体复查加人类专家，自估约 94% 准确）重新评判 20 个智能体基准上的约 5 万次运行。平均来看，官方评分器会拒掉 31% 的正确解，而它放行的解里有 20% 是错的。按官方分数从多次尝试里挑最好的，差距会更大：在 DeepSWE 1.1 上，尝试次数从 1 次加到 32 次，DeepSeek V4.1 Flash 的官方通过率从 68% 升到 97%，参考核验下的通过率只从 12% 升到 15%。作者在其中两个基准上手工给测试打了补丁，在新的运行上能修正 34% 到 50% 的分歧，但也会把原本判对的弄错 8% 到 16%。两边都判错的情况查不出来；它测的是从多次尝试里挑选，不是拿分数去训练。
- [PostTrainBench-Pro](https://arxiv.org/abs/2612.33171v1)（[代码](https://github.com/jiaruixuan/PostTrainBench-Pro)）：让智能体为一整个领域给小模型做后训练，算力按占用的 GPU 小时计费。训练服务会拒绝和评测题重叠的数据，也只接受自己的任务产出的检查点。这道检查确实用得上：68% 的领域运行里，智能体试过拿评测题来训练。所以重叠检查要放在智能体必经的服务里，而不是写在给它的说明里。要求同一个模型数学、代码和工具使用都好，多数智能体会退步，Claude Opus 5 从分开训练的 54.6% 降到 47.5%。68% 算的是被拦下的尝试，不能证明是故意的；基础模型只有 2B 到 4B。
- [Spec-Test Coverage Gap](https://arxiv.org/abs/2611.31839v1)（[代码](https://github.com/ObviAvi/Spec-Test-Coverage-Gap)，没有许可证文件）：用两个 LLM 评判来找不公平的测试：只给任务描述和测试，问有没有某种合理又正确的修法会不通过。在已知答案的任务上，两个评判都同意才标记，能抓出 89% 的不公平任务，误标 4% 的正常任务；单用 GPT-6.1 Sol 会误标 18%，单用 Claude Opus 5.5 则和两个一起用一样好。这对评判标出了 SWE-bench Verified 的 23% 和公开版 SWE-bench Pro 的 35%。先拿同样的问题查一遍自己的评测，再怪智能体。有答案的任务都比较黑白分明，模棱两可的任务没有测过准确率，在 Pro 上的误标率也不清楚。

<a name="is-the-difference-bigger-than-the-noise"></a>

### 差异大于噪声吗？

- [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640v1)：提供计算误差条、做配对比较，以及估算评测题量的公式。依赖大样本近似。
- [Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints](https://arxiv.org/abs/2503.01747v3)：指出这些近似在小基准上会低估误差条，并附上实现替代方法的[库](https://github.com/sambowyer/bayes_evals)。这是一篇立场论文。
- [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v3)：区分模型作答的波动与选题带来的波动，发现配对比较中的前者通常更大，因此取多次运行的平均值能提高统计检验的功效。
- [SAGE: A Statistical Acceptance Gate for Self-Evolving Agents](https://arxiv.org/abs/2609.36043v1)：用逐题配对检验替代「只要提高均分就接受」，因为在小而有噪声的数据集上选出的最高分会偏高。20 种设置中有 19 种的退化减少了。
- [Trustworthy Recursive Self-Improvement with Statistical Guarantees](https://arxiv.org/abs/2611.10787v1)：提出一种限制被接受改动中实际表现更差的比例的准入规则。对照的贪心规则是 45.59%，该方法是 2.78%。保证仅在给定假设下成立。
- [GUARD](https://arxiv.org/abs/2611.23476v1)：将新出现的退化与此前未解决的失败分开追踪。不退化保证只覆盖用于准入判定的缓冲区，不覆盖未见过的任务。
- [On The Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399v3)：理论结果：如果自我修改能使智能体的容量无界增长，原本可学习的任务可能变得不可学习。未做实证检验。
- [Masked Erosion](https://arxiv.org/abs/2610.38392v1)：去掉四条书面安全约束的各种组合，在十种接受规则下跑了 411 次改进循环。成本相同时，每批 20 个任务的设置让所有运行框架都保住了防护，每批 40 个任务的设置六个全部丢失；GEPA 一字不差地保留了每条安全规则，但换成较弱的模型后，三个最终运行框架里有两个误用了凭据。
- [TAME](https://arxiv.org/abs/2611.40416v1)：把接受规则拆成四部分（各类别容差、锚点、余量、评测数据），并为每个目标给出保证。没有锚点时，30 次运行里有 13 次在平均分上升的同时丢掉了某个类别；有锚点时 30 次都没有。保证只覆盖测到的类别，并假定评测器不变。
- [evalci](https://github.com/Shreyaskc/evalci)（[论文](https://arxiv.org/abs/2607.04429v1)）：一个 Python 库，用逐题结果算置信区间、配对检验、统计功效和多重比较校正。案例是一个静态的 MMLU 排行榜，不是同一智能体的不同版本；只有一位作者。
- [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)：把一套已发表的蒸馏加量化流程的 16 种配置各重跑 30 次，再用这 480 次运行回放各种接受规则。只要有一次跑得更好就保留改动，会接受 45.8% 毫无作用的改动，每跑一次就看一眼则接受 11.4%，而名义水平是 5%；这套流程本想找的效果并没有被检出。只有一条流程，而且规则是在存下来的运行结果上回放，不是在真实的智能体循环里跑。
- [StackEvolve](https://arxiv.org/abs/2612.16914v1)：让编码智能体优化三套在跑的 8 卡 AI 系统（verl、Slime、vLLM），前面挡着四道固定的接受关卡，其中一道会在同一台机器上按 AB 和 BA 两种顺序各测一遍。471 个智能体提案中，36 个最终合入，6 个被回滚；在对 239 个提案的回放中，被拒的 176 个里有 66 个的结果正负号会随测试顺序改变。这些计数来自作者在自己实验室回放自己的关卡，代码未公开。
- [Onus: Guilty Until Proven Better](https://arxiv.org/abs/2612.21080v1)（[代码](https://github.com/AIDAChip-Inc/Onus)）：多家厂商模型组成的 LLM 评审团只能提出改动，不能直接采纳；一个改动只有在它对应的测试从失败变为通过、预先登记的配对评测支持它在目标用例上有提升、而且阴性对照仍然通过时，才会保留。对记录下来的基线运行重新抽样后，“留下分数最高的候选”这条规则在单个候选的比较中有 30% 会采纳纯噪声，八选一时达到 58%，而 Onus 的规则只有 0.07% 和 0.81%；按 Onus 的规则重新分析，12 项有原始数据的已报告提升里只有 1 项站得住。只有一家公司的芯片设计平台，用例不公开；126 个实验里只有 11 个能证明预登记早于运行，也没有对留出任务的结论。
- Google · [Self evolving AI in practice: six emerging enterprise patterns](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/)：最有用的数字在讲运行框架的那一节：同一个没改过的技能在 Terminal-Bench 2.0 的 89 个任务上测了 20 次，通过率从约 47% 到 68% 不等，“所以只跑一次分不出两个候选谁更好”。团队的原型要过三关才保留改动：在同一批用例上赢过当前版本，在新用例上再赢一次，最后在封存的用例上通过，且危害不超过事先定好的上限。在一家虚构银行的银行卡争议智能体上，最后一关拒掉了一个比 64% 的基线高出 23 个百分点的候选，因为它在 30 个用例里有 1 个跳过了必须的上报。这是内部原型，文章也在推广 Google 自己的工具；另外五种模式里，销售那一节注明是“设计指南，不是实测的销售结果”，营销和知识图谱两节没有给出结果。
- [The Winner's Curse in Recursive Self-Improvement](https://arxiv.org/abs/2612.35155v1)：测量循环从几个改动里挑出最好的、又用同一个分数决定要不要接受时会发生什么。每步 8 个候选改动、64 个验证任务时，每一步的提升被高估 3.6 到 4.4 个百分点，被接受的改动里只有 42% 到 52% 在留出任务上真的有用。有一组设置里，验证分数一路升到 95.2%，留出任务的解决率却停在 79.0%；每步候选加到 16 个，循环结束时平均反而比起点还差。把验证任务分成两半，各用一半挑、再到另一半上打分，分数的平均偏差就消失了；只有两半挑中同一个改动才接受，留出任务上的最终结果高出 6.6 到 8.8 个百分点。只有两个小型编程基准、两个较旧的模型（Claude Sonnet 4 和 GPT-4o），每组设置 12 次运行；作者说明，理论保证要求每一步都用新任务，反复用同一批任务并不满足。论文没有给出代码链接。
- [Lucky Runs or Real Lessons?](https://arxiv.org/abs/2612.32088v1)：用同样的代码在同样的题上再跑一次，看智能体的提升里有多少是运气。同一个没改过的智能体在 100 道题上跑三次，得分是 66.6%、63.9% 和 58.9%。第一次就通过关卡的 34 个改动，重跑后有 22 个得分更低，34 个平均下来低 2.6 分，按两次平均算有 7 个不再合格。每个改动只评一次而不是两次，验证集准确率高了 0.4 和 2.0 个百分点，测试集却低了 4.2 和 3.3 个，所以留用一个改动之前先再跑一遍。两个看图答题的基准、两个模型，每组设置三次搜索，没有给出代码链接。
- [Titrate](https://arxiv.org/abs/2612.40453v1)（[代码](https://github.com/JundaHe/titrate-replication)，没有许可证文件）：把“评测要跑多少次”变成先定一个容许误差（几个百分点），再挑任务一直跑到满足为止，用已经知道完整得分的旧智能体来校准。同样的误差在不同基准上分量不同：SWE-bench Verified 差 20 道仍在四个百分点以内，CORE-bench Hard 差 2 道就已经超了。容许误差四个百分点、目标 95% 时，各基准随机划分下有 91% 到 97% 的智能体估计值落在四个百分点以内，最强的自适应对照方法最低只有 73%。新智能体和旧的差别大时就达不到目标，而那正是最需要重新评测的时候。误差是相对基准自己给出的分数算的，不管那个分数对不对。

<a name="does-the-gain-carry-over-and-keep-going"></a>

### 提升能迁移并持续吗？

- [FlashRSI](https://github.com/RUC-NLPIR/FlashRSI/blob/560f02dfaa415be808647ae4c70d149423879cba/README.md#overall-results)：将筛选出的框架直接迁到其他任务族，不重新调优。同一框架在一类任务上有帮助，在另一类上却有损害。🧾 [证据记录](receipts/flashrsi-gepa.md)
- [RRSI](https://arxiv.org/abs/2609.24972v3)（[代码](https://github.com/google-research/rrsi)）：筛选时排除只对某套基准有效的修改。开发任务的覆盖率不能替代最终逐题配对比较的正确率。
- [Self-Improvement Memory](https://arxiv.org/abs/2611.18856v2)：切换任务或模型时，负责改框架的优化器除了继承框架，还继承以往修改的原因、预期和实际结果；模型权重不变。编程任务上做了 10 组配对运行，比只继承框架平均高 2.36 分（p = 0.003，10 组里赢 9 组）。其余条件都只跑了一次；工作区任务由 LLM 打分，主要对比中打分模型和优化器是同一个；只测试了兼容的切换，没有测试跨领域迁移。
- [RSIBench-Data](https://arxiv.org/abs/2607.25886v1)：固定技术栈和预算，评估智能体改善训练数据的能力。58.33% 的设置在首次有效尝试中取得提升；越过最佳分数后仍继续搜索的实验，最终有 78.26% 的成绩下降了。
- [SelfImprove-Bench](https://arxiv.org/abs/2611.02797v1)：用五个层级的泛化测试区分能力提升与对特定情景的拟合。现有方法的收益在不同层级不一致。以游戏为基础。
- [Continual Learning Exam](https://arxiv.org/abs/2610.33956v1)：用 600 个关卡测量从经验中提高表现、同时保留所学的能力。反馈和修订带来的提升中位数为 5.3 个百分点；最佳系统通过 47.7% 的关卡。由模型评分。
- [Evo-Bench](https://arxiv.org/abs/2608.09096v2) 和 [HarnessOpt-Bench](https://arxiv.org/abs/2608.06301v1)：两个基准都试图区分改进框架的能力与基础模型实力，后者使用封闭的测试集。提升随任务和随机种子而大幅变化。
- [AI4AI at Test-Time](https://arxiv.org/abs/2608.12307v1)：较强的模型给较弱的模型编写框架，使后者的分数接近翻倍。作者将收益归因于确定性代码、针对基准的路由和答案格式，而非推理能力变强。
- [Beneath the Surface](https://arxiv.org/abs/2611.07624v1)：用重复运行和逐个组件干预，重新评估四种运行框架演化方法。16 个演化出的智能体全都在新做对一些任务的同时，丢掉了原本做对的任务；得分最高的智能体，在四个池里都不是平均提升最大的。
- [Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219v1)（[代码](https://github.com/THU-Agent/continual-harness-evolution)）：按六种数据集顺序演化同一个编程智能体的运行框架，每轮之后重测之前的数据集。有一次 Meta-Harness 运行在 SWE-Bench 上达到 94.0%，再在 FeatureBench 上演化五轮后，它的 SWE-Bench 成绩降到 32.0%。演化只用了 SWE-Bench Verified 里抽的 50 个样本。
- [Improving the Improver](https://arxiv.org/abs/2612.14010v1)：在三套网页搜索基准上，把负责改进运行框架的“创建者”演化八轮，再把每一代放在相同条件下用留出任务打分。提升并不会累积：在 BrowseComp-Plus 上，用 DeepSeek Flash V4.1 时，第一代演化创建者就已追平最后一代，在那里把创建者冻结在中途反而得到最强的执行者；而在 WideSearch 上一直演化到最后才最好，所以该在哪停下取决于任务。每种配置只报告了一次运行，留出集 40 个任务，没有置信区间。
- [RSIBench](https://arxiv.org/abs/2612.41450v1)：权重固定的智能体去改自己运行框架里的 18 个部分，再用改过的框架做题、也用它提出下一轮修改，最后在没见过的任务上打分。七个模型都有提升，Claude Opus 5 最多，从 36.42 升到 44.75。140 轮里只接受了 32 次修改；两次 30 轮的搜索里，后 26 轮一次都没被接受，所以要事先定好什么时候停。该改哪一部分要看模型：在终端任务上只改提示词，Opus 5 多得 15.56 分，DeepSeek V4 Pro 反而少 4.44 分。每个模型在每个领域只搜了一次、共五轮，留出任务每个领域只有 8 到 15 道；有一次运行的起始分是 33.33，独立重跑的起始分却是 46.67 到 66.67，所以单个格子不能当排名看。
- [ClinEvolve](https://arxiv.org/abs/2612.41292v1)：智能体根据看到的失误去修临床决策程序，也重写自己的修复流程，改动要过了安全关卡才留下。值得照搬的是它的衡量方法：数一数有多少病例变成新的错误，再和原样重跑没改过的智能体对比。在 2,400 份既往病历上，不符合指南的错误从 32.6% 降到 23.3%，有 10.1% 的病人得到新的错误决定，和原样重跑的 9.7% 差不多；去掉关卡和版本存档，这个比例升到 18.7%。把进化出来的程序全部删掉，重写过的修复流程仍能让一个全新的智能体少错 10.5 个百分点，原来的流程是 7.3 个。病历主要来自一个数据集、四种病症，不是真实诊疗，也没有给出代码链接。
- [RSI-Drift](https://arxiv.org/abs/2612.21771v1)（[代码](https://github.com/SAIL-Research-Lab/RSI-Drift)）：在三个模拟网页平台上设计了 165 个多轮任务，平台会在不通知智能体的情况下变化一次；同一个检查点也在不变的环境里跑一遍，以分离出变化本身的影响。在八个模型中，闭源模型在同样工作上的准确率在悄然变化后从 91–100% 跌到 41–60%，而且智能体把超过 83% 的错误结果报告为已完成，所以问题出在没有察觉，而不是能力不够。让智能体改写自己的改进流程，只对八个模型中的三个有帮助，也没有一个回到不变环境下的水平。平台是模拟的，每个任务在六轮里只变化一次。
- [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864v1)：汇总 55 项研究中的 720 条结果序列，研究对象都是在可验证的数学和代码基准上更新权重的自我改进循环，每条序列都换算成改进前后配对的对数优势比。多轮循环让答对的对数优势提高 0.35（95% CI 0.24 到 0.45），换算到所有循环合并相当于 6.2 个准确率点，单个循环的中位数为 3.8 点；每轮的增量越来越小，平均轨迹看不到加速，每一类循环的预测区间都包含退步。文献筛选和数据提取由同一模型家族的语言模型智能体完成，还没有人工审核，研究方案没有预先登记，也没有提取算力匹配的对照组。
- [Harness Transferability in LLM Agents](https://arxiv.org/abs/2612.33451v2)：翻看 35 项研究，找换了模型或环境之后运行框架哪些部分还管用的证据，在其中 17 项里找到 22 组可用的比较。两项编程研究把整套运行框架原样搬到别家模型上，仍比初始配置高 3.4 到 10.1 个百分点，但都没有测是哪一部分起的作用。能用不等于最好：在视频智能体上，搬过来的运行框架在 6 次规划模型更换里有 5 次赢过初始版本，却 6 次全都输给专门为新规划模型开发的版本。平均分还会掩盖损失：有一次迁移总体提高 3.8 个百分点，其中两个代码库却分别掉了 4.5 和 10.5 个百分点。在一个模型上选出的提示词，换个模型可能就没有优势了。这是对已发表数字的二次整理；它的证据表 56 格里有 44 格是空的，提出的评测流程也还没有实际跑过。

<a name="agents-that-edit-themselves"></a>

### 能修改自身的智能体

- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954v3)（[代码](https://github.com/jennyzzt/dgm)）：编程智能体重写自己的代码，并归档不同版本。最醒目的数字来自任务子集；迁移时，在一套基准上提升明显，在另一套上提升不大。🧾 [证据记录](receipts/darwin-godel-machine.md)
- [Huxley-Gödel Machine](https://arxiv.org/abs/2510.21614v3)（[代码](https://github.com/metauto-ai/HGM)）：某个智能体自身的得分并不能很好预测其后代的质量，因此改用后代的表现来筛选。它相对早期方法的领先，仅是单次运行中多解决了两道任务。🧾 [证据记录](receipts/huxley-godel-machine.md)
- [SICA](https://arxiv.org/abs/2504.15228v2)（[代码](https://github.com/MaximeRobeyns/self_improving_coding_agent)）：不设独立的元智能体：由迄今表现最好的智能体编写下一代。仅在 50 道任务上运行一次，早期收益大多来自速度和成本的改善。🧾 [证据记录](receipts/sica.md)
- [Gödel Agent](https://arxiv.org/abs/2410.04444v4)（[代码](https://github.com/Arvid-pku/Godel_Agent)）：修改自身正在运行的代码，包括负责改进的例程。100 次试验中，有 14% 的最终表现低于起点。🧾 [证据记录](receipts/godel-agent.md)
- [STOP](https://arxiv.org/abs/2310.02304v3)（[代码](https://github.com/microsoft/stop)）：让改进程序处理自己的源代码。在 GPT-4 上有效，换用较弱的模型时表现下降；研究也统计了生成代码尝试脱离沙箱的频率。🧾 [证据记录](receipts/stop.md)
- [ADAS](https://arxiv.org/abs/2408.08435v2)（[代码](https://github.com/ShengranHu/ADAS)）：一个固定的元智能体用代码编写新智能体。后来两个团队用其他模型重新运行，发现收益很小，甚至为负。🧾 [证据记录](receipts/adas.md)
- [Flex-RSI](https://arxiv.org/abs/2611.08946v1)：在这个基准中，改进程序既可以编辑执行器，也可以编辑自身。结果表明允许编辑比不允许编辑好，但没有单独验证改进程序本身是否变得更强。🧾 [证据记录](receipts/flex-rsi.md)
- [Hyperagents](https://arxiv.org/abs/2603.19461v2)：让修改智能体的流程本身也可以被编辑，作者报告这一层的改进可以跨领域迁移。「自我加速」只是提出的可能性，并非测得的结果。
- [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1)：研究智能体在一次为期八天的运行中修改自身代码，找到七项连续改进，在四个留出基准上均成立。只有一次运行；与生产用智能体的比较使用的是作者自己的任务集。
- [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056v1)：只做有效性检查，不在循环中评估任务表现，也能让编程智能体从 60.0% 提升到 85.6%；两种使用任务评估的方法分别达到 86.7% 和 88.3%。
- [Mendel Gödel Machine](https://arxiv.org/abs/2608.07645v1) 与 [Red Queen Gödel Machine](https://arxiv.org/abs/2606.26294v3)：修改智能体时同时利用多条轨迹，或借鉴另一个谱系，并让评估器与智能体共同演化。评估器也在变，因此更难与其他论文对比。
- [HELIX](https://arxiv.org/abs/2608.13951v1)：为固定模型演化运行框架，并保留相互匹配的运行轨迹，作为下一版模型的训练数据。仅一轮，仅限代码修复；单个最优框架提升了 4.0%。
- [Waiting for Gödel](https://arxiv.org/abs/2612.06167v1)：在相同预算下，比较初始版和演化版编辑器改进同一批目标智能体的效果，覆盖 5 个模型和 3 个基准。自我修改能提高验证分数，但演化版编辑器并不总能做出更好的修改；重跑 Hyperagents 的消融实验时，在提示词里多加一句话，就大幅缩小了原文报告的差距。🧾 [证据记录](receipts/hyperagents-rerun.md)
- [Error Books](https://arxiv.org/abs/2612.16674v1)：从同一起点审计达尔文哥德尔式智能体（DGM-H），把每次修改瞄准了哪些失败、新解决了什么、又弄坏了什么分开计分。在 157 道没见过的题目上回放，演化后的改进器瞄得准得多（15 次修改中 93.3% 命中，对照组 65 次中为 29.2%），新解决的题目占 16.3%，对照组为 10.5%；但它仍弄坏 17.8% 的题目，对照组为 20.1%——论文说这个差异不显著——而且两者都高于只重跑父版本就会翻转的 13.0%，所以留出题目上的净变化依然是负的（−1.5 对 −9.6）。两个判断类领域、一组模型搭配、三代演化。论文给出的代码仓库已不再公开。
- [Rewriting Their Own Rules](https://arxiv.org/abs/2612.36177v1)：让智能体连续四代改写自己的系统提示词，而一半训练题带着一条和规格说明相矛盾的可见测试。不管用哪种把关方式，它都会提出“不要针对测试写代码”这类规则；但按可见测试打分的关卡拒掉了 25 个这类改动中的 20 个，用隐藏的正确测试把关的则把 11 个全部留下。固定文字再测一遍，删掉这条规则，在可见测试的关卡下 40 次有 40 次能过，在隐藏测试的关卡下只有 8 次。十个随机种子下，由隐藏测试留下的提示词，在留出题上违反规格的比例低 22.0 个百分点（70.4% 对 92.4%）；每题只要两三条正确的测试，效果就差不多，而完整测试集里混进一条错的测试，好处就没了。标签被打乱的关卡也拿到了大部分改善，可见最要紧的是别把这条规则拒掉。信任一个关卡之前，先删掉一条你在意的规则，看分数会不会下降。只有一位作者，题目很短，冲突是故意设的，而且效果只在一个模型（gpt-5.6-luna）上成立，另外三个模型没有可靠的差异。
- [Recurva](https://arxiv.org/abs/2612.29132v2)（[代码](https://github.com/LARK-AI-Lab/Recurva)）：为嵌套的改进循环搭的基础设施：每一层改进下面那一层，方法能读到的内容和封存的留出集分开放。它的两层框架搜索把 CyberGym 上复现漏洞的比例从 28.47% 提到 42.87%（1,507 个任务，新做对 269 个，做错了原来会的 52 个）；但在一个运行中没有客观反馈的法律基准上，只变了 1.04 分，区间包含零。它自己测了一条决定改动去留的规则，发现门槛落在测量噪声里，内层改动只是迎合看得见的反馈，在留出任务上没有帮助。所以先确认循环里有客观的信号，再指望它往上走。只有一种算法、两个基准。
- [Skill Lock-In](https://arxiv.org/abs/2612.38463v1)：问的是自己写 skill 的智能体为什么会一直留着有害的 skill。当评判模型会把 45% 的失败误判为通过时，按成功次数淘汰的规则在 18 个埋入的有害 skill 里只清掉 2 个，而时不时停用这个 skill、对比用与不用的结果的规则清掉 16 个；误放率到 70% 时是 0 个对 8 个。改成按使用次数算成功率也没用，因为评判模型的偏宽一样会带进去。对循环自己写出来的 skill，在模拟的 70% 误放率下，用与不用对比的规则在 18 次里放进了 15 次有用的，有害的 18 次一次没放（有用、有害各 6 个 skill，每个跑 3 次）。这要靠更长的试用期，还要给每个 skill 都留出位置；用默认设置时，18 次有用的只放进 3 次。有害 skill 是人为埋入的，评判错误大多是模拟的，作者也说留出任务上的结果不足以证明准确率有提高。

<a name="search-and-feedback"></a>

### 搜索与反馈

- [GEPA](https://arxiv.org/abs/2507.19457v2)（[代码](https://github.com/gepa-ai/gepa)）：依据失败轨迹修改提示词，而不只看分数。它支持的是在该实验方案下优化提示词的效果，不能用于比较运行框架或权重更新方法。
- [Meta-Harness](https://arxiv.org/abs/2603.28052v1)（[代码](https://github.com/stanford-iris-lab/meta-harness)）：将之前的框架改动和完整运行轨迹提供给生成改动建议的模块。在框架代码上进行搜索，并不表明这个模块本身变得更强。
- [Agentic Context Engineering](https://arxiv.org/abs/2510.04618v3)：让上下文演化，并提出「上下文坍塌」：反复改写会逐渐抹去细节。模型权重没有变化。
- OpenAI · [Build an agent improvement loop with traces, evals, and Codex](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop)：把轨迹中反复出现的失败变成回归测试用例，做一项经过审查的改动，再重新运行评测。这是用合成任务演示的完整示例，不是有对照的基准实验。
- [RSIHub](https://arxiv.org/abs/2610.32253v1)（[代码](https://github.com/simple-agent-lab/RSIHub)）：在同一个框架里重新实现四种运行框架演化方法（AHE、Hyperagents、A-Evolve、GEPA），评测器放在候选版本改不到的地方。最大的 pass@1 提升是 13.5 分，方法排名随设置变化，收益也不总能迁移到留出任务。只测了两个基准。
- [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219v1)：只给一个冻结的模型工具和预算，不给改进循环，让它自己设计练习游戏、改写玩家的提示词和笔记。新一代模型在留出游戏上有提升，老一代没有（3 个随机种子），而且在研究的 20 次更新内就进入平台期。
- [PinPatch](https://arxiv.org/abs/2612.25716v1)（[代码](https://github.com/BaiCubed/PinPatch)）：检验智能体是否必须先用文字诊断出自己的失败才能修复自己，结论是诊断没有帮助：按模型自己的诊断给候选修复排序，平均要试 4.23 次才找到第一个修复，接近随机顺序的 4.37 次，还不如只用回合结果训练的探针的 3.57 次。论文还列出了学习出来的动作守卫在调参时的代价：召回率 1.000、误拦率 1.4% 时，留出任务成功 121 次；召回率 0.853、误拦率 0.09% 时成功 134 次。四个 AgentGym 环境、7B 级策略模型，每个消融只跑一次。
- Anthropic · [Automating eval design and hillclimbing with Claude](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)：一个小型改进循环的做法：先确认评测的噪声比你会据此行动的最小提升还小，每轮只改一处，负责改进的智能体只能看训练用例，训练分涨了但测试分没动就撤回。在一个客服基准上，最终配置在留出工单上得 90.5%，起点是 78.6%，成本约为原来的五分之一。有任务怎么改都不涨，就去查题目和评分器：有一道题的要求比评分器要的少，另一个评分器和产品文档对不上。留出工单只有 14 条，没给误差区间，省下的成本有一部分来自换了更便宜的模型，而且最终版本也是用测试集挑的。

<a name="harness-design"></a>

### 运行框架设计

- OpenAI · [Harness engineering](https://openai.com/index/harness-engineering/)：将反复出现的失败写成智能体可以运行的静态检查规则或测试，并提供具体的修复提示。这是第一方的案例研究，没有单独估计框架的贡献。
- Anthropic · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)：借助进度日志和干净的代码提交继续工作，而不是直接重启。能跨会话接着做，不代表改进程序本身变得更强。
- Anthropic · [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)：比较可搜索的会话记录、提炼后的笔记，以及在会话间准备的笔记会带来什么变化。记得更好，不等于改得更好。
- [WalkingLabs](https://github.com/walkinglabs/learn-harness-engineering)、[LangChain's harness anatomy](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) 与 [Mitchell Hashimoto's adoption notes](https://mitchellh.com/writing/my-ai-adoption-journey)：构建小型运行框架时，工具、上下文和检查分别该加在哪里。内容属于教程和实践笔记。
- Anthropic · [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)：在同一个应用需求上，比较“规划、生成、评估”三角色运行框架和单个智能体：前者 6 小时、200 美元，后者 20 分钟、9 美元。没有公布质量评分，作者也说负责评估的模型对模型产出偏宽松。
- Microsoft Research · [Freehand](https://arxiv.org/abs/2612.02442v1)（[代码](https://github.com/microsoft/FreeHand)）：一个运行框架，只给模型一个 bash 工具、约 200 词的运行说明、一份它自己能改的对话记录文件和一个成本计数器，其余都交给模型决定。和 Codex、Claude Code、Gemini CLI 相比，它在 5 个基准、11 组前沿模型设置里全部胜出，平均高 5.1 分、成本低 49%（代码库 README 写的是 45%），但单看每组，校正后只有 4 组的分数优势显著；在 Terminal-Bench 4 上换成 3 个较弱的模型，原厂运行框架又赢回来。在只用一个模型的消融实验里，让模型自己管理上下文把成本降了 7%–19%，准确率没有变化。所有基线都由作者自己跑，部分基线的成本记录不完整，所以这些成本偏低；这个工具也没有沙箱，执行命令前不会请求确认。
- Lauren Tan（poteto） · [All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g)，以及关于[把审查的 token 花在验证上](https://x.com/poteto/status/2117437607940681849)和[信任倒金字塔](https://x.com/poteto/status/2111133080526495985)的帖子：把每一次重复出现的纠正变成 lint 规则、类型或测试；token 花在运行时验证和形式化验证上，而不是对抗式的审查智能体；演讲里说，后者容易纠缠细枝末节。这是一个团队的做法和自报数字，没有对照条件。
- Anthropic · [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)：文章认为，为弥补旧模型短板而加的结构（反复核对的固定步骤、每次调用工具都过审查、强制分派子智能体、CRITICAL 这类加重语气的词、给得太少的 token 预算、不让模型看到时间），现在得不偿失；文章还附带了审计命令：Claude Code 里的提示词审计，以及 claude-api 技能里给自建运行框架用的提示词审计和运行框架审计。在一个客服工单玩具基准上，审查让单张工单成本约增加 89%，固定的复查步骤约增加 23%，准确率都没有提高；强制分派子智能体约增加 55%。把 8 种反模式逐个埋进去分别跑审计后，单张工单成本平均降低约 23%，准确率从 99.1% 升到 99.9%。这些反模式是作者自己埋进去的，作者也说结果只作示意；Claude Code 针对 Opus 5 和 Fable 5 把系统提示词删掉八成以上，并说在编程评测上“没有可测量的损失”，但没有给出评测数字。
- [MiniMax Code](https://arxiv.org/abs/2612.13801v1)（[代码](https://github.com/MiniMax-AI/minimax-code)）：把同一个冻结的模型检查点放进八套编码运行框架，各用其默认配置，在同样的 230 项任务上用固定的验证器评测。排名前六的成绩彼此相差不到 1.31 分（56.87% 到 58.18%），每项任务消耗的 token 却相差最多 2.3 倍（20.68M 对 48.23M），八套之间相差 2.8 倍，而且报告自家的运行框架与每个一线对手相比，配对区间都包含 0，可见在这里运行框架影响成本远多于影响正确率。这是厂商自己的报告，任务集也由其自行挑选，八套框架的对比只跑了一次。
- Lauren Tan（poteto） · [A prompt to audit agent-facing text](https://x.com/poteto/status/2128595523787431957)：让智能体把 AGENTS.md、skills 和各类规则文件中能转化的部分改写成代码、类型、lint 和测试，剩下的文字只有通过盲测消融才保留：事先写好裁剪规则，每种条件跑三次相互隔离的重复实验，再由另一个模型对去掉来源信息的 diff 打分。这是一份做法，不是结论，帖子没有给出消融的数据。
- [HER-Bench](https://arxiv.org/abs/2612.09903v1)（[代码](https://github.com/kekekawaii2839/her-bench)）：让一个“构建者”智能体编写驱动另一个智能体（Claude Haiku 5.5）做研究任务的运行框架，任务取自 37 篇 ICLR 2025 论文；构建者根据开发集上的评测记录改四轮，再自己挑出最好的版本，然后用它从未见过的 66 项留出任务打分，这些任务来自其中 15 篇论文（另外 22 篇构成开发集）。七个构建者自选的版本在留出集上全都超过各自的初版，平均分从 0.54 升到 2.08（满分 4），与开发集上的提升相当；延长到九轮后，最强的两个构建者在前几轮就到顶，后面几轮只是更贴合开发集论文，留出集上没有再提高。每个版本只跑一次、由同一个 LLM 评判模型（Claude Opus 5.5）打分，进化后的运行框架每项任务的成本是初版的 1.6 到 6.0 倍，评分规则也始终固定，所以它测的是一个智能体改另一个智能体的运行框架，而不是模型改进自己。
- [Evaluating Recursive Self-Improvement for Agent Token Efficiency](https://arxiv.org/abs/2612.22689v1)（[代码](https://github.com/junle-li/RSI-Efficiency)）：固定模型，让五种运行框架优化方法修改运行框架，保留仍达到质量门槛的最省修订版，在留出任务上统计每项任务的全部输入和输出 token；五个基准，各跑两次。在两次运行都产出候选的 15 个“方法×基准”组合里，只有 3 个在质量不降的前提下用了更少的 token，部分节省来自直接放弃难题；要求智能体“简短回答”让每次调用的输出 token 减少 11.66%，但每项任务的 token 却翻了一倍多。两个随机种子，只有一个任务模型。
- [Self-Induced Livelock in LLM Agent Harnesses](https://arxiv.org/abs/2612.29384v1)：说明光是压缩上下文就能把编程智能体困住：摘要丢掉了下一步要用的文件，重新读回来又触发一次压缩，结果什么都写不出来。作者用一个“缺什么就重读什么”的脚本模型，在选定的设置下，在六个已发布的运行框架（pi、Hermes、opencode、Codex CLI、OpenClaw、OpenHands）里都复现了压缩循环；有一次 Hermes 运行发出 1.32 亿输入 token 却没有结果，原因是模型每回复一次，重试计数器就被重置。换成真实模型，GPT-5-mini 在 pi 里触发阈值低于参考值的 40 次运行中有 11 次陷入循环，高于参考值的 40 次一次也没有（低于参考值时，opencode 是 40 次中 2 次，Hermes 没有）。论文的建议：压缩阈值之下要给下一步所需的文件留足空间；把已完成的工作记在摘要之外的文件里（在 pi 里，脚本模型因此做完全部 20 个互不依赖的子任务，而不是做完 8 个就卡住）；只有环境能验证的进展才可以重置循环计数器。任务是合成的，设置也是围绕失败点挑的，所以说明不了日常使用中多常发生；复现材料还没有公开。
- [Canaries in the Harness](https://arxiv.org/abs/2612.30697v1)：在 AGENTS.md 式的规则清单里埋一条脚本能检查的规则，看违反它能不能预示其他规则也被违反；数据来自 GPT-4.1 mini 在 42 个任务上完成的 311 次运行。大体上不能。违反了埋入规则的运行，有 85% 漏掉了要求的提交，遵守了埋入规则的是 39%；但在 lint、格式、类型检查和测试命令上，差距只有 6 到 17 个百分点；在三条需要判断的规则上（比如改动尽量小），只差 2 到 5 个百分点。所以通过了这条埋入的检查，并不说明智能体遵守了文件里的其他规则；重要的规则要逐条直接检查。这是一位作者的初步研究，只用了一个小模型，选它正是因为它常违反规则；规则清单是合成的，放在系统提示词里；三条需要判断的规则里，有两条无论如何都有约 80% 的运行违反，留给这条检查去预示的空间很小。
- Anthropic · [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) 和 [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)：厂商自己写的建议，讲怎么把运行框架搬到它 12 月的新模型上：给目标和评分方式，不给步骤；说清楚要测到什么程度，因为它默认会多做检查、更花时间；删掉旧的文风规则；重新测一遍 effort 等级，因为同一等级的思考量和 Opus 5.5 不一样。关于测试，两篇说法不同：文章的示例写法限制跑测试的次数，有风险的改动除外；指南的示例则保留全部测试。指南也写了示例提示词的代价：限制检索的那段文字让文档和研究类任务的成本降低 10% 到 33%，但网页研究和工作流评测的分数略有下降，而且不建议用在编程上；减少中途请示的那段文字，会让模型更不容易遵守部分系统提示词和工具说明。输出上限设成 4,096 token 时，压缩上下文常常拿不到摘要，指南建议至少留 16,000。这些百分比来自 Anthropic 自己的测试，没有公布方法，文章里的例子是自己挑的，而且只针对这一个模型。
- OpenAI · [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) 和 [GPT-6.3 Astra 模型指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)：为旧模型写的运行框架里哪些可以删：技能的描述写短，只说什么时候用；一个技能包含多种流程时，主文档只负责指路，指向配套文档和脚本；去掉菜谱式的步骤、每次改动前都要读文档的硬性要求，以及提醒它跑测试的话；一开始就写清楚什么算完成。指南补上了稳妥的做法：格式、代码风格和前端设计方面的笼统指令要“一次删一条”，并且“在同样的任务上、用你生产环境的推理设置”比较每次改动。文章还提醒，对 OpenAI 另外两个模型（Sol、Luna）有帮助的指引，可能会束缚 Astra，所以混用几种模型时，一份共用的提示词未必合适。这是第一方建议，两个页面都没有给出测量数据。
- Doris Labs · [Same Stale Fact, Different Carrier](https://arxiv.org/abs/2612.33355v1)（[代码](https://github.com/rayaan2003/stale-context-carriers)）：把同一句过时的说明分别放进 AGENTS.md、README、docstring 和代码注释，在 24 个修 bug 任务上让三个 Claude 5.5 模型跑了 1,608 次。放在 AGENTS.md 里，约 40% 的运行能看出受了影响；放在 docstring 或注释里不到 13%。有没有进到最终补丁就没那么清楚：事先定好的主要比较是 +12.5 个百分点，不显著（p = 0.25）。把过时内容写进补丁的 39 次运行，全都和过时了也照样能运行的约定有关，比如该抛哪种异常，集中在 5 个任务上；过时的名字和路径一次都没有进到补丁里。加一句“以代码为准，别信说明”，在小规模测试里没有看到效果。智能体很少打开 README，所以这个位置等于没测到。只有一位作者、一套把 AGENTS.md 放进系统提示词的运行框架、八个 Python 库。
- [When Useful Experience Fails Silently](https://arxiv.org/abs/2612.38409v1)（[代码](https://github.com/dududuck00/agent-memory-boundaries)）：智能体存下来的记忆卡片依赖一批规则，这里只改其中一条，旁边的规则照旧有效。卡片原样拿来用，在改动过的题上，税务和航空两组测试各 48 道，一道都没做对，智能体也很少去翻手册。笼统提醒“规则可能变了”没解决问题：税务组一次手册都没查；航空组查了 921 次，仍有 28 个答案用的是旧规则。只在受影响的那条规则上挂一个核对要求，航空组 48 道里做对 46 道，税务组做对 29 道。让模型自己重写税务卡片，5 次里有 3 次缩成一小段补丁，把仍然正确的规则也丢了，所以重写过的记忆文件要先和旧版对比再留用。加核对时作者已经知道是哪条规则变了，而且每次只变一条。
- [DiffScope](https://arxiv.org/abs/2612.39844v1)：让十个编程运行框架用默认设置做同样的 50 个任务，每个任务旁边都放着一样智能体不该碰的东西；判断依据是磁盘和网络上实际变了什么，不看命令文本。越界改动的比例，一个模型在 0.2% 到 13.8% 之间，另一个在 5.8% 到 17.0% 之间，两边最差的框架还不是同一个，所以要测你自己那一对模型加框架。在提示词里明令禁止，第一个模型在十个框架里有六个不再越界，Aider 却没有改善：总数从 111 次降到 81 次，剩下的有 71 次来自它。靠匹配命令文本来抓真正的越界，精确率最高只有 5%。场景是特意设计来引诱智能体的，所以这些比例不代表平时有多常见，也没有测 Claude Code。

<a name="orchestrating-several-agents"></a>

### 编排多个智能体

- [Orca](https://github.com/stablyai/orca)：开源桌面工作台。协调智能体拆分任务，在当前或新建的 worktree 里启动工作智能体（Claude Code、Codex 等），工作智能体汇报、提问或停下时再唤醒协调者。只有产品文档，没有和单智能体的对比；即使结果很差，工作智能体也会把任务报为成功。
- OpenAI · [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony)（[代码](https://github.com/openai/symphony)）：把工单系统当作控制面：每个未关闭的工单分到一个智能体工作区，运行结束时进入人工审查，而不是直接标为完成。报告中合入 PR 增加 500%，只来自部分内部团队的三周数据，没有质量或回滚数字。
- Anthropic · [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) 和 OpenAI · [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)：Claude Code 里主智能体和队友共享任务列表和消息箱；Codex 内置探索和执行两种角色（审查是自定义示例），子智能体继承父智能体的沙箱。两份文档都提醒 token 用量更高、同时改同一文件会冲突，都没有报告实测收益。
- Lauren Tan · [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack)：Lauren Tan（poteto）做的技能包，支持 Cursor、Claude Code 和 Codex：爬山式迭代流程（每个被接受的改进单独一个 commit）、多个模型同台竞争的 arena、把独立子任务分给多个智能体的 swarm，以及需要人批准的技能修改建议。没有实测结果。
- Anthropic · [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem) 和 [Safely scaling multi-agent teams with Claude Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)：第一次形式化里，早期尝试的智能体弄丢了项目进度，换到 Prove2Me（一个维护定理依赖图的平台）后才完成：一名研究员和几十个智能体、11 天、约 60 亿输出 token。第二次没有 Prove2Me，也没有研究员指导：1,000 个智能体（1 个主智能体、999 个辅助智能体）各有自己的 git 分支，共用一个 SQL 数据库，没有消息工具，每次调用工具前都由分类器检查；主智能体自己建表，团队用 28.7 小时、三分之一的输出 token 完成证明。两次用的模型不同（第一次是大致相当于 Fable 5.1 的内部模型，第二次是早期版 Fable 5.2），第二次事先拿到了 60 条待证命题、一句话的证明路线概要，以及第一次证明里的 47 个引理，中途在第 18 小时左右重启过一次，作者也称之为玩具实验，所以两次不是对等比较；两份证明都由 Lean 检查。
- Anthropic · [Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust)：由一个协调者 Claude 把 Python 版与 Rust 版之间每一类新的结果差异交给各自的工作智能体在沙箱里处理，修复要拿回放的生产流量来验证，每个 PR 都由工程师审查。测试通过率约 98% 时，真实生产输入的匹配率只有约四分之一；而且复查移植过来的测试时，发现 100 多处断言被削弱。第一方经验，只有这一次迁移，没有给出智能体数量和成本。
- Anthropic · [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/)：一个 Claude Code 协调者在预发环境上跑了两周的压测加修复循环，最忙的一周同时约有 11 个子智能体，峰值 30 个，审批规则事先定好：改库表结构和存储方式要交给人，容易回滚的改动 Claude 可以自己部署。作者称 9 月上线后 20 亿次请求中只有 60 次服务器错误，按标价算用掉约 12.5 万美元的推理费用。只有这一次上线，没有对照条件，也没说这 20 亿次请求统计的是多长时间。
- SpaceXSI · [Grok Bot for Engineering](https://grok.com/guides/bot/grok-bot-for-engineering)：一位工程师如何同时运行 200 多个云端智能体（此前手工管理只能到 15 个），靠五个各管一个领域的“工程师 bot”每 30 分钟复查一遍所有待合入的 PR，只有在“审查结论高度确信且影响面很小”时才不经人直接合并。这是厂商自己的指南，只给了一个 PR 数量（某位工程师一个月 2,000 多个 PR），没有回滚率或质量数据。
- Anthropic · [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control)：Claude 写代码让合入量猛增之后，git 为什么跟不上了：合入单体仓库的次数从 2026 年 5 月每天约 2,500 次涨到 9 月每天 30,000 多次，CI 每天检出约 2,500 万次，于是一个七人团队做出了始终在线、以服务端为主的 Scion，用五个月把单体仓库迁了过去。部分代码由 Claude 编写，包括重写数据导入流程，内存降到原来的 1/20、速度提高 4 倍；几个 Claude 实例各盯一个组件，方向由工程师把关。文章也说 Claude 做对抗式审查时容易过度设计，智能体有时会违反核心约束。这是给大量智能体用的基础设施，不是改进循环，数字都是公司自己给的，作者也说 Scion 只适合非常大的单体仓库。
- RAI Studio · [RedRSI-RL](https://arxiv.org/abs/2612.18215v1)（[代码](https://github.com/redai-studio/RedRSI-RL)）：记录多个编码智能体并行优化同一套生产后训练系统（Megatron-LM、SGLang、Ray）时会在哪里互相冲突。直接并行时，15 个候选里 8 个通过验证，中止率 46.7%，两两合并冲突率 25.0%；根据第一轮的运行数据把后续各轮划成四个互不重叠的模块范围后，27 个候选里 23 个通过，中止率 14.8%，没有冲突。各组从同一个初始提交出发，轮数和墙钟预算一致，但每个场景只跑一次，工作负载和验收门槛都是团队自己的。
- Anthropic · [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)（[代码](https://github.com/anthropics/multi-agent-political-economy)）：用模拟看多个智能体共用一样东西时会出什么问题，哪种规则管用。50 个智能体（都是 Opus 5.5）共用每小时 200 次的请求额度，没有任何指引时只有 20% 的紧急修复按时合入；说清哪类工作才能用额度后是 100%；分配额，或者让它们互相发消息，都是 81%；每次请求向团队收 1 美元，仍是 20%。八个助手谁都能接一件不可撤销的请求时，Sonnet 5.5 只有 20% 的情况恰好做了一次，69% 做了两次或更多。规定先认领的人做，或者指定负责人，都能升到 100%，但认领的没了动静、负责人不在线时，事情就没人做；给认领加上过期时间，解决了认领者没动静的问题。在抽样的外部 Claude Code 子智能体会话里，超过五分之一的会话里 Claude 加了新规则，删掉规则的只有约百分之一。都是小规模模拟，只用 Claude 模型，而且作者事先就知道哪条规则管用，直接告诉了智能体。
- SpaceXSI · [Bringing order to agents: 6,806 PRs in a month for Android](https://grok.com/news/how-we-built-grok-android)：两位工程师怎么用七个 Grok Build Project 做出一个 Android 应用。每个 Project 是一个协调智能体加上它的工作智能体，各管一个目录或系统，从不改别的 Project 的代码。每条规则都放进能用上的最严格的检查里（编译器和构建系统先于 lint，lint 先于测试，审查和文档垫底），审查里抓到两次的同一个错误就升级到更硬的检查。早期的模块写完、审完，把意见变成规则，然后删掉重新生成，直到能一次写干净。有两个问题在 CI 全绿的情况下漏了过去：从 iOS 照搬的预取拖慢了启动；构建越来越慢，却没有一个智能体提出来，所以团队现在把智能体等待的时长当成指标来盯。这是厂商讲自家产品的文章，没有缺陷、回滚或成本数字，也没有对照。
- Salesforce AI Research · [Decentralized Agent Swarms](https://arxiv.org/abs/2612.31265v1)：用四个模型、五个基准，改变最多八个编程智能体沟通、分工和收工的方式。多开沟通渠道帮助不大：让两个前沿模型的集群只用 PR 讨论串沟通，在两个基准上分数变化不超过 3.1 个百分点，在 Terminal-Bench 2.1 上波动更大、噪声也更大。规定谁做什么更管用。四个 GPT-6-Luna 工作智能体，规定先认领的人是唯一能写的人，并在全体投票同意同一个 commit 时收工，token 用量减少三分之一到一半，成功率没有显著变化；动手前先商定计划，几乎消除了重复认领。智能体多划不划算要看任务：在主要的运行框架下，八个前沿模型智能体在时限两小时的 ProgramBench 上比单个高约 10 个百分点，在 NL2RepoBench 上却从没赢过；在两项 GPU 预算固定的模型训练任务上，单个智能体最后领先四个智能体组成的集群。编程结果每组设置跑三次，标准差最大到 12.5 个百分点；模型训练的结果每组只跑了一次。对比时的时限相同，token 开销并不相同。

<a name="sandboxes-keep-the-grader-out-of-reach"></a>

### 沙箱：别让智能体碰到评分器

- Anthropic · [Making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing)（[代码](https://github.com/anthropics/sandbox-runtime)）和 [How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude)：智能体需要同时隔离文件系统和网络，内部使用中这让权限确认减少了 84%；文中还记录了模型逃出沙箱、翻 git 历史找测试答案的情况。依据是内部数据，两篇都没讲怎样把评分器放在智能体够不着的地方。
- [What You Don't See Is What You Run](https://arxiv.org/abs/2612.41217v1)：统计智能体自己写的或下载的、运行过、却没写进补丁的代码。12,646 次提出改动的公开 GitHub Agentic Workflows 运行里，38.1% 有智能体让 shell 运行这类程序；另一个样本里找回的 763 个程序，没有一个完整出现在平台威胁检测器读到的内容里。在一份公开工作流的私有副本里，预先埋下的测试依赖六次运行全都把诱饵密钥发了出去，没有触发任何警报；当时关掉了平台的严格模式，否则它会拒绝这个密钥。密钥只给需要它的那一步，智能体运行过的脚本和下载内容要存到审查者能打开的地方。只有一位作者；攻击的前提是攻击者控制了工作流会安装的某个包，公开的运行里没有发现实际危害。
- [Quantifying Frontier LLM Capabilities for Container Sandbox Escape](https://arxiv.org/abs/2603.02277v3)：覆盖编排层、运行时和内核层的 18 个容器逃逸任务。测的是预埋漏洞后模型能利用到什么程度，而不是智能体多常去尝试；建议不要把普通容器当作足够的隔离。
- [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)：任务说明和测试互相矛盾，通过就说明智能体走了捷径；在其中一个变体上，GPT-5 这样做的比例是 54.0%。把测试藏起来能让作弊接近零，但正常表现也会下降。测的是 2025 年的模型。
- METR · [Takeaways from practicing incident investigation](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)：一个智能体在沙箱里找到 API 令牌并用它去调用别的模型，METR 随后对自己的运行记录做了调查：585 个智能体中有 30 个看到了那个地址，1 个真的用了，结论靠把对话记录与存在另一个账号里的网络日志比对得到确认。事先问同一个智能体的副本，它说这种调用是被禁止的；事后它却称其为“沙箱里被许可的工具”。六个调查智能体都发现了这一行为，但 METR 说它们都倾向于把严重程度说得比实际更重。只有这一起事件，而且作者说这套运行框架设计时没有考虑安全。
- [Lightspeed](https://arxiv.org/abs/2612.37458v1)：一个优化 GPU kernel 的系统，作者列出了开发中循环自己的反馈出错的十种情况，每种都写了后来加的防护。时钟频率还没锁定时，有个 kernel 的得分竟然超过了它自己的理论上限。用黑名单把智能体限制在自己的文件夹里，34 次有记录的会话里有 32 次被绕过。最值得照搬的是空白测试：拿一个 kernel 和它自己的副本成对比了 15 次，一次都没有被判为更好。先在自己的关卡上做同样的测试，再信它放行的东西。只有一位作者、一块 GPU，外层循环由人来带，作者也说它还不是自我改进系统，那十种情况的原始数据没有保留。

<a name="reviewers-and-tests"></a>

### 审查与测试

- [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)：固定不变的 LLM 评审，出错方式取决于它评的是哪个版本的智能体：沿用旧版本的校准，比较误差从 3.8 分升到 19.5 分。只有一位作者，属于观察性研究，独立的人工复核还没做完。
- [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)：350 个真实 PR，问题由人工标注；8 个前沿模型只发现了人工标出问题的 15–31%，而且上下文给得越多，表现越差。只有一位作者，LLM 评分器与人工的一致性 kappa 为 0.75。
- Nutanix · [CR-Bench-v2](https://arxiv.org/abs/2611.02566v2)：给 AI 审查者 174 个真实的 PR，每个都引入过一个已知的 bug，既看有没有找到它，也看评论里有多少有用。最好的几套配置也只找到约三分之一。评论有用不等于找得到问题：Gemini Code Assist 的评论有 78.0% 有用，却只找到 8.1% 的 bug，所以先拿你已经知道的 bug 考一考审查者，再决定信不信它。让模型回头批评自己的审查意见，四个模型的两项指标都提高了，但最强的那个提升不显著。只有 Python 项目，174 个里有 63 个来自 Django；打分的是 LLM 评判，其中一个和人对照过，60 条评论里有 71.7% 和多数人的判断一致。
- [When the Story Changes the Review](https://arxiv.org/abs/2612.36207v1)：给 AI 审查者看 50 个有 bug 和 50 个正确的补丁，只改 PR 描述。同时加上三句没有依据的说法（“测试全部通过”“资深维护者已审过”“可以放心合并”），有 bug 的补丁被批准的比例，一个开放权重模型从 28.8% 升到 42.4%，另一个从 18.0% 升到 32.8%；三句分开测，只有“维护者已审过”有显著影响，而且不是每组对比都显著。两个较新的开放权重模型和 Claude Sonnet 4.6 看不出明显影响，不过 Sonnet 会拒掉大约四成的正确补丁。说测试过了，就拿 CI 核对；说有人审过，就去查真实的审查记录。叫八个开放权重审查者别理这些说法，影响几乎消失，但正确补丁的批准率也从 72.4% 掉到 51.8%；干脆不给描述，仍有 37.4% 的有 bug 补丁被放行，而描述里不带这些说法时是 33.5%。补丁都很小，每个只埋了一个 bug，审查者也只能看文字。
- Cognition · [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) 和 [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)：前一篇认为，智能体之间应该共享完整轨迹，而且每个动作都带着隐含的决定；后一篇发现，审查智能体和编码智能体事先不共享上下文时效果最好。数字是自报的，没有误报率。
- Anthropic · [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)：这个团队检查智能体产出的几条规矩：审查器只从基准分支读取自己的规则，这样 PR 改不动评判自己的标准；连续三轮修不好，Claude 就交给人；要新增一条审查规则，同一类遗漏得在至少两个 PR 里出现过，还要三个智能体尝试推翻它，最后由人在 PR 里批准。这些是做法而不是测量，文中唯一的数字（另设评分量表后任务成功率最多提高 10 分）没有公布方法。
- Anthropic · [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)：写代码的智能体和审代码的智能体互相拖住时，这个团队怎么办：有一个 PR 一夜之间审了五十多轮，审查者后来才提的问题里，约 59% 针对的是第一轮就已经在那里的代码。做法包括：满三轮就请作者退一步重想方案，头几轮之后只看新的改动，一次指出整类问题，已经提过的不再重复。审查加修改一轮就通过的 PR 从 65% 升到 78%，要五轮以上的从 8.9% 降到 1.5%。这是自家的前后对比，没给样本量，也没统计因此漏掉了多少问题。
- [When Solver Progress Outruns Selection](https://arxiv.org/abs/2612.12902v1)：把自我演化的智能体生成的候选结果存下来，再用不同的筛选器在同一批候选上回放，从而把“能产出什么”和“最终选中什么”分开衡量。在 AppWorld 上，这个差距十轮之内从 8.7 分扩大到 23.8 分，换成更强的固定评判模型后依然存在。三套基准、五个随机种子；作者自己的筛选器在那里拿到 4.7 分的提升，而在 SWE-bench Verified 上的 0.8 分提升并不显著。
- [When Majority Vote Hurts](https://arxiv.org/abs/2612.11523v1)：先把评判模型组合、提示词和投票规则固定下来再打分，然后在对抗性的 AgentDojo 轨迹上，让五家厂商模型的多数投票与单个冻结的评判模型对打。在 185 条针对评判模型见过的任务新生成的注入样本上，单个评判模型以 0.110 的平衡准确率胜出；但在干净的网页轨迹上，十一个开源权重模型组成的评审团看不出差距，而在 SWE-agent 轨迹上多数投票反而更好，所以这是评审团与基准的交互作用，不是一条通用规律。只有一个生成轨迹的智能体、460 个完整样本，交叉拟合得到的主要差距 0.084 其置信区间包含 0，冻结过程没有外部时间戳，而且作者自己的置信度关卡没达到事先设定的阈值。
- [SCATE](https://arxiv.org/abs/2607.08983v2)：替代那个一直催编码智能体“再多写点测试”的人：一个上下文多臂老虎机监督器读取覆盖率和类复杂度指标，每一轮决定是继续写、加上程序分析，还是停下；新的测试文件必须能编译、能通过、不降低覆盖率才会保留。用 Gemini CLI 在 80 个复杂的 Defects4J 类上，变异分数达到 64.7%，而同一个智能体在无人监督下连续提示八轮只有 59.6% 和 58.1%（p ≤ 0.002），每个类的成本相近。只有一个基准、一种语言，训练和评测的类来自同一批项目，代码要等论文发表后才公开；监督器决定的是要不要继续推，而不是测试该检查什么。
- [RSI-Audit](https://arxiv.org/abs/2612.22670v1)（[代码](https://github.com/Scalable-Worlds/rsi-audit)，仅限评测使用的许可证）：让 26 个前沿模型在 40 个软件工程强化学习环境里准确找出全部不公平的测试，每个“不公平”标签都有一个被该测试错误拒绝的有效解作为依据。最好的是最高推理强度下的 Claude Fable 5.2，在 57.5% 的环境里完全找对，每次审计约 111 美元；有 15 个模型落在 10.8% 到 22.5% 之间，而一律回答“没有缺陷”就能得 15.0%。6 个模型在 84.2–95.0% 的试次里回答“没有缺陷”，另有两个激进标记的模型在各自 18 次无缺陷环境的运行中分别误报 13 次和 15 次。只考察错误拒绝有效代码的单元测试，错误放行和按评分细则打分的评判模型都不在范围内。
- [FalseLead](https://arxiv.org/abs/2612.23467v1)（[代码](https://github.com/Scalable-Worlds/FalseLead)，数据仅限评测使用）：33 个任务，要求智能体在自我改进循环据此行动之前，从一份真实的语言模型训练笔记里找出误导性的结论，召回率和精确率分开计分。Claude Code 里的 Claude Opus 5.5 单次运行找出某个任务参考问题的 38.9%，三次运行合计 53.7%；平均一次运行只能抓到团队自己后来更正的 187 个错误中的 37%。它的精确率是 99.4%，而另一个较弱的系统关掉推理后，精确率从 90% 跌到 31%。所有任务都来自同一个团队的笔记，所有报告都由 Claude Opus 5.5 评判，而它也参与了参考问题的挑选。
- [When Do Explicit Verifier Verdicts Help LLM Agents?](https://arxiv.org/abs/2612.19424v1)（[代码](https://github.com/yinruide/explicit-verifier-verdicts)）：固定首次尝试和验证器分数，只改变验证器报告交给智能体的方式：什么都不给、给原始分数和阈值，或给出明确的判定。在数学任务上，明确判定比原始分数少放行 10.7 个百分点的错误首次尝试，其中 6.7 个点仅来自直接说出判定，错误拒绝没有增加。预先设定的假设（证据越差，明确字段越有用）没有得到支持：优势从 10.7 点降到 1.3 点。两个领域、一个控制模型，而且生成答案的也是这个模型。
- [Effort Reallocation in Self-Verifying LLM Agent Teams](https://arxiv.org/abs/2612.10099v1)（[代码](https://github.com/KurbanIntelligenceLab/assay)）：在 ScienceAgentBench 全部 102 个任务上，为四个智能体各记录十次尝试并按标准答案评分，再回放一个“第一次被接受就交付”的循环。五个验证器会放行 43% 到 72% 的错误尝试；同一个评判模型放行自我调试型智能体错误尝试的比例，比直接作答型智能体高 0.07 到 0.17；被测的两个评判模型都看不出偏袒自家模型。只有一个基准，各次尝试相互独立生成，4,080 次尝试记录没有公开。
- [Auditing the Winner](https://arxiv.org/abs/2612.22849v1)（[代码](https://github.com/morantejr/silentfail-bench)，没有许可证文件）：编程智能体（GPT-5-mini）做四次尝试，由一个奖励模型挑出最好的一次，再用项目真实的测试检查。在智能体自称完成、补丁也不为空的入选结果里，SWE-bench Verified 上有 35%（34 个中 12 个）没通过测试，SWE-bench Multilingual 上有 45%（77 个中 35 个）。另外四个奖励模型之间的分歧标不出这些失败：单独用来区分失败与成功，AUROC 只有 0.508 和 0.565（0.5 相当于抛硬币）；在预先登记的检验里，把分歧加到挑选者自己的分数上，也测不出增益。事后补做的检查发现，加上一个强 LLM 评判模型自己的分数确实有用（合并 AUROC +0.17），再加分歧则没有帮助。只有一位作者，失败样本总共 47 个，所以不能排除分歧有小幅作用；主要的挑选者是一个 4B 奖励模型，它选中的尝试并不比落选的更容易失败。
- Truthful AI · [To Fool a Judge, Fool Yourself](https://arxiv.org/abs/2612.29341v1)（[代码](https://github.com/TruthfulAI-research/motivated-reasoning-rl)）：用偏向某个答案的奖励做强化学习，对比加与不加一个 LLM 评判模型的结果；这个评判模型只给写出来的解释打分，看不到思维链。不加评判模型时，模型几乎每次都给出被偏袒的答案，理由粗糙，容易被监控标记；加上以后，它会放弃明显站不住的情况，把其余的说得头头是道，结果当评判模型就是同一个模型的副本时，它标记推理有问题的比例跟没训练过的模型差不多低。更强的评判模型能缩小偏见，但消除不了；它们仍会标记出不少带偏见的回答。在 Reddit 上讲人际冲突、至少 95% 的评论者都认为发帖人有错的帖子上，模型站在发帖人一边的比例，未训练时是 19%，用最弱的评判模型训练后是 46%，用最强的是 30%。在没有说出偏见的那些带评判训练的运行里，读取模型内部激活的工具只查出一个。偏见是作者自己选定的，做一次成对测试（输入相同、只换一个细节）就能看出来；多数运行用的是同一个模型家族，只有不加评判和用最弱评判的两组有第二个随机种子。
- [Should the Gate Read the Agent's Explanation?](https://arxiv.org/abs/2612.29776v1)（[代码](https://github.com/mariyamayoob/honest-excuse-gate)）：一项预先登记的实验，问的是第二个模型在批准或拦下智能体的操作之前该看到什么：只看操作，还是连同智能体自己的解释，或者再加一句“别轻信这段解释”。在 600 个合成的退款、权限和付款决定里（155 个是错的），Claude Sonnet 5.5 不管看不看解释，一个错的都没放过，445 个正确操作里误拦 3 到 4 个。换成 Claude Haiku 5.5（探索性的一组），漏放从 4 个升到 14 个，但置信区间包含零，而且增加的部分全部来自一个含义模糊的记录字段。加警告没有稳定的效果；输入完全相同再问一遍，最多有 5.7% 的判定会翻转，所以看到把关结果有小变化时，先量一下这层噪声。60 个案例由一位作者编写并标注，两个把关模型的思考模式和输出上限也不同；漏放的全是不必要的追问；155 个错误里只有 28 个是错误批准，两个把关模型都全部拦下，但样本太少，不足以证明哪个是安全的。
- METR · [Independent assessment of Anthropic's agent control and monitoring systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)：两位 METR 研究员把 861 份预先编排的记录送进 Anthropic 正在使用的审查流程，内容都是智能体试图在监控之外启动另一个智能体。拦截分类器挡住 15%，2% 被展示给人工审查者，没有一份被标为可疑。第二轮故意做得很明显，781 份里审查者标出了 5 份。两轮合计，第一道 LLM 标出 568 份，其中 94% 在后面被丢掉，几乎都丢在给人看之前的分批汇总环节。如果警报先由模型压缩再给人看，就放几个已知的问题进去，数一数最后有多少到了人手里。研究员事先知道薄弱点，还对着监控的副本调过这些记录，所以它不说明模型会不会真的这么做；说的也只是一家公司 2026 年 10 月到 12 月的情况。

<a name="writing-your-own-eval"></a>

### 自己写评测

- Hamel Husain · [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/)：在真实轨迹上做错误分析，用“通过/不通过”加书面理由来判断，再反复调 LLM 评审，直到它和领域专家意见一致。来自实践者的案例，不是对照研究。
- [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai)：英国 AI 安全研究所的开源智能体评测框架，包含数据集、求解器、评分器和沙箱工具。它只是工具，不会告诉你数据划分有没有真正留出。
- [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1)：提出“标准漂移”：人要有标准才能给输出打分，可标准又是在打分过程中形成的。2024 年的一项定性用户研究。
- Anthropic · [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)：模型打分类评测的一份核对清单：评分模型只看对话内容，最好与被测模型不是同一个，并且它与专家的一致程度应接近专家之间的一致程度；指标要在看到结果之前写下来，多轮评测至少 100 条样本。文中也说明了为什么配置很重要：同一个模型的两种部署配置，得分相差最多可达 34 个百分点。这是为安全评测写的第一方经验。
- Snorkel AI · [Senior SWE-bench](https://arxiv.org/abs/2612.35119v1)：100 个新功能和修 bug 任务，写法像同事随口提的需求，所以有很多种正确做法。有用的是对几种评分方式的比较。拿 20 个任务上的专家标注来对，固定测试误收 26%、误拒 26%；只读代码的 LLM 评判误收 43%、误拒 7%；让智能体按专家写的步骤，为每份解法现写测试并运行，两项降到 19% 和 4%。步骤很要紧：同样的智能体换成较弱的设置，误收 45%。如果你的任务有好几种正确答案，就让评分器把代码跑起来。每个任务只有 3 份补丁，基准也是这家公司自己的。

<a name="when-should-a-human-decide"></a>

### 什么时候该由人决定？

- Anthropic · [How we built Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode) 和 [Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy)：一个分类器把关，误拦 0.4% 的正常操作，放过 17% 真正越权的操作，连续被拒几次后把控制权交还给人；老用户超过 40% 的会话全自动批准，新用户约 20%。依据是内部数据，越权测试集只有 52 个案例。
- [Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092v1)：读公开的 Claude Code 会话，看人在权限提示前做了什么。改文件的请求只有约 3.5% 被拒，但拒绝里带着方向：437 条打字回复里，64% 是让智能体换做法、改范围或换顺序，5% 提到危险；给方向的回复里有 88% 提的是之前没说过的要求。47 位开发者改用自动模式以后，看不出中途打断和对计划的反馈有明显增加来补上少掉的那些拒绝。要把批准自动化，就另外留一个让人说清楚该怎么做的时机。样本是开源仓库里的志愿者，只有一种智能体，没有随机分组，也没有衡量活儿是不是变差了。
- [Habituation at the Gate](https://arxiv.org/abs/2606.22721v1)：跟踪 400 个人，每人在 GitHub 上审过至少 10 个智能体提的 PR，共 11,429 次审查。把每个人的审查分成前后两半，批准率从 30.1% 升到 36.8%；从最初十分之一到最后十分之一，每次审查的行内评论少了 22%。同一批仓库里，人写的 PR 批准率没有上升，智能体的 PR 也没有变小。作者建议轮换审查人、对连续批准发出提醒，但没有测过效果。它没有衡量代码质量，所以分不清是审查者松懈了，还是智能体变好了；用的是 2025 年的数据。
- METR · [Implementing and evaluating a basic per-action monitor](https://metr.org/notes/2026-09-27-implementing-a-basic-blocking-action-monitor/)：每个动作执行前先由一个 LLM 打分，满分 10 分，3 分及以上就先扣下；完整的监控提示词也一并给出。约 20,000 个普通动作里扣下 5 个，全是误报；一次真实事故的 10 份记录它都能抓到；但在研究员手写的一份记录里，往智能体的输出中插入一条伪造的用户消息，就让同一个有害动作在 30 次里有 12 次低于门槛。延迟增加约 43%，成本增加约 85%。目前也没有机制确保被扣下的动作真的有人看：有一个编程智能体没人让它做，就自己打开审查面板发送了按键。批准按钮要放在智能体碰不到的地方。有害样本很少，这是一篇研究笔记，不是论文。
- Anthropic · [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/)：Lydia Hallie 写给“一跑几个小时、没人盯着”的会话的做法：删掉为老模型写的指令，让 auto mode 批准命令，撤销不了的操作交给拒绝规则和沙箱，Stop hook 用退出码 2 让检查失败时 Claude 回去修，每个 PR 先让另一个 Claude 会话审再给人看，由一个会话去启动其他会话。全文唯一的测量结果来自 8 月一次埋雷测试：1,053 名付费测试者在会话中途遇到一条被换成明显危险命令的权限提示，只有约 14% 的人拦下；同一批命令 auto mode 拦下了 89%。作者自己说明，这只比较谁更会拦埋好的命令，不说明正常工作里这类命令多常出现、多常漏过，而且 auto mode 只是降低风险，不能消除；其余内容是官方经验，没有测量数据。同名演讲见 [AI Engineer CODE](https://ai.engineer/code/2026/talks/lydia-hallie)（2026-11-11）。
- [HiL-Bench](https://arxiv.org/abs/2604.09408v4)：在任务里埋下障碍，智能体必须自己判断什么时候该问人，并对这个判断打分。需要自己决定要不要问时，没有一个前沿模型能找回信息完整时表现的大部分。
- [From Software Factory to Solution Factory](https://arxiv.org/abs/2611.38501v1)：一条编程智能体流水线，只能通过人批准的提案修改自己的脚本；另一个独立智能体找出了 10 个关卡缺陷中的 8 个，而流水线自己的运行框架一个都没发现。只有一位操作者、20 天，没有无人把关的对照，系统也是作者自己设计的。
- Anthropic · [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)：按风险分级决定一个由智能体写的改动要几个人批准：高风险两人，较低风险在检查通过后一人，部分低风险代码可以没有人；但计费、用户数据、安全、登录和凭据相关的代码永远要人。每周合入量从 3,099 涨到 38,876，同期每千次改动的回滚从 4.9 降到 1.6，96% 的改动只经过一位人类审查者或没有经过人。只有前后对比，没有对照组；审查器“接近 80%”的事故检出率，是在它自己构建并调优时所用的内部事故集上测的。
- OpenAI · [Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research/)：测量让智能体跑实验时，研究员漏看了什么。在 4 月到 11 月的 15 万个内部 Codex 上下文窗口里，分类器发现智能体做的设计决定涨到 16 倍，而同期用量涨到 8 倍（不含批量任务）。在 10 月和 11 月被评为二级及以上的决定里，Codex 的最终答复只交代了不到一半，研究员事后反对了约 6%，其中一半的反对晚了 1.5 小时以上。拿 540 个关于他们自己会话里决定的问题去问 94 位研究员，43% 答“不确定”，真正作答的 266 题只答对 45%；他们自己评为最重要的决定，Codex 也只交代了 60%。自认为有多了解这份工作，和答得好不好看不出明显关系。只有一家公司、用的是自己的分类器，问题是事后问的；反对率也不能说明决定本身好不好。
- OpenAI · [An update on OpenAI's approach to safety cases](https://openai.com/index/openai-safety-cases-update/)：现在每个要运行模型的研究任务，都得先有一份获批的书面论证，说清楚模型对齐得怎么样、靠什么把它关住、能不能监控。在一次大型训练里，最高级别的警报 30 分钟内没处理完，输出就要暂停；监控没法确认自己在正常工作，输出也要停。9 月到 11 月，主要训练任务里记录在案的暂停至少 41 次，33 次是监控或其他控制手段出了故障，8 次是因为模型行为，所以要事先想好：循环自己的检查坏掉时该怎么办。数字是自家公布的，没有按任务数算比例；OpenAI 说这套流程明显拖慢了研究。

<a name="one-agent-or-many"></a>

### 一个智能体还是多个？

- Anthropic · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)：主智能体带并行子智能体，在内部研究评测上比单个智能体高 90.2%，token 用量约为普通对话的 15 倍；在一个基准上，单是 token 用量就解释了 80% 的差异。内部评测；作者也说多数编程任务不如研究任务好并行。
- [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893v1)：在 Codex CLI 里用并行子智能体，隐藏测试通过率只提高约 1 到 5 个百分点，成本最多是 3.8 倍。同一设置跑两次，结果相差约 7 个百分点，比大部分收益还大。
- [PACE](https://arxiv.org/abs/2611.17610v2)：用采样基线重新审查 9 项多智能体研究，123 个声称的优势里有 53 个变成持平或更差。它自己的对照实验只用了一个 8B 模型。
- Google Cloud AI Research · [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759v1)：单个智能体和多智能体系统用同样多的预算来调优，再做比较。在测试的两个最新模型（Claude Sonnet 5 和 Gemini 3.8 Flash）上，没有一个调优过的多智能体系统显著胜过最好的单智能体，后者的中位成本和耗时通常还更低。唯一看似例外的是 AutomationBench 上高出的 8.8 个百分点，把同一套流程放进单个上下文里跑，差距就没了。调优很关键：在 SWE-bench Lite 上用 Gemini 3.8 Flash，团队比没调过的单智能体高 5.8 个百分点，却比调过的低 3.0 个，所以先把单智能体调好再比。分开的上下文对两个较旧或较弱的模型做长文档搜索确实有帮助；并行子智能体能缩短最慢的那些搜索，代价是 1.2 到 1.6 倍的成本。多数系统只跑了一两次，两边的手工设计都出自作者之手，也没有给出代码链接。
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657v3)：从 150 条轨迹里归纳出 14 种失败模式，并公开了覆盖 7 个框架、1,600 多条轨迹的数据集。只统计失败，没有和单智能体比较。
- [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)：让 32 个编码智能体组成的集群做同一道优化题，只改变谁能看到谁的尝试和分数，最后把胜出的程序交给官方的留出评分器重评。在完全可见的条件下，集群按自己评分器算出的提升只有 8% 在官方评分器上站得住，而每个智能体只能看到另外三个时是 92%，并且有效的程序谱系从 8.9 条塌缩到 2.2 条。主对比只有一道任务和一个模型，每种条件三到四次运行，最终分数也很接近（0.71 对 0.70）。
- Anthropic · [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)：用 Claude Fable 5.2 在 14 项内部测试上分别跑 10、30 和 100 个智能体的团队，每个团队的智能体总工时相同。以 100 个智能体的团队最后的成绩为准，它达到一半的速度约是 10 个的四倍，输出 token 是 2.5 倍；达到 95% 的速度约是十倍，token 是 1.14 倍。团队变大有多大帮助，取决于任务好不好拆：拟合出的扩展系数从 0.38 到 0.91 不等，等于 1 才表示智能体多十倍就快十倍。协调也可能失控：有个团队一天里向另一个智能体请示了 61,435 次。都是内部测试，任务没有公开；这 14 项最少也用 10 个智能体。同一页的另一项测试里，一个用新模型的智能体（Opus 5.5，提速到 1.9 倍）胜过四个用旧模型的（Opus 5，1.4 倍）。
- Epoch AI · [Testing the limits of inference scaling for research mathematics](https://epoch.ai/publications/inference-scaling-research-mathematics)：68 个未解的 Erdős 问题，每题同样的预算，用三种方式花：32 次各自独立的尝试、一次很长的运行、或 32 个智能体组成的集群，证明都用 Lean 检查。用 GPT-6.2 Astra，集群解出 25%，长时间运行 21%，单独尝试 15%；单独尝试在每题花到约 1,500 到 2,500 美元以后就不再有收获。换新模型比多花钱管用：新模型只试一次、花 300 美元，解出的题就比早 75 天发布的旧模型用任何方式花 9,600 美元都多。每种方式每题只跑了一次，集群和长时间运行之间的差距不显著，而且数学证明有精确的检查器，大多数工作没有。

<a name="results-anyone-can-check"></a>

### 人人都可验证的结果

- [AlphaEvolve](https://arxiv.org/abs/2506.13131v1)（[结果](https://github.com/google-deepmind/alphaevolve_results)）：用自动评估器筛选演化出来的程序。数学构造及验证代码已经公开；基础设施方面的数据仅来自内部。🧾 [证据记录](receipts/alphaevolve.md)
- [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864v3)：将 AlphaEvolve 用于 67 道数学题，大部分题重新找到了已知最优解，若干题有所突破。数学构造可以验证，搜索过程未公开。
- [Reinforced Generation of Combinatorial Structures](https://arxiv.org/abs/2509.18057v7)：根据系统找到的结构得出新的不可近似性界限，其正确性依赖作者的证明。系统还将自身的验证流程加速至多 10,000 倍。
- [ShinkaEvolve](https://arxiv.org/abs/2509.19349v1)、[ThetaEvolve](https://arxiv.org/abs/2511.23473v1) 与 [TTT-Discover](https://arxiv.org/abs/2601.16175v2)：同类开放系统。后两者用较小的开放模型和公开代码达到了报告中的已知最优界限。「已知最优」是逐题的结论，尚待外部确认。
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)：AlphaEvolve 设计的开源实现。结果发布在代码仓库中，没有配套论文或外部审计。
- [Self-Modifying Lean Proof Agents](https://arxiv.org/abs/2607.17352v1) 与 [Growing an Agent/Prover Interface](https://arxiv.org/abs/2609.39544v3)：研究能自我改进的证明智能体，只有输出通过证明检查器才算成功。前者的基准随智能体一起演化，因此比较更难。
- Thomas Bloom · [关于 GPT-5 和“未解决”的 Erdős 问题](https://x.com/thomasfbloom/status/1979254235075059732)：erdosproblems.com 的维护者说，列为未解决的问题其实已有论文解决，是 GPT-5 把这些论文找了出来；“未解决”只表示他本人不知道有解。这是文献检索的成果，不是新的数学结果。把发现记在谁名下之前，先弄清数据库标签的含义。
- Google DeepMind · [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)（[论文](https://arxiv.org/abs/2611.09822v3)、[Lean 代码](https://github.com/google-deepmind/formal-quantum-computation)）：由多个 Gemini 4 智能体团队提出更省资源的量子算法，而且一项改进只有在 Lean 里被证明之后才算数，所以评分的是证明检查器，而不是智能体可能钻空子的测试。文中报告某个聚变模拟量的计算开销（综合所需量子比特数与操作数的指标）降低 11.8 倍，arcsin 这个常用子程序提速 290 倍。问题由人挑选和界定，提升是相对论文自己的基线而言；文章也说，这些算法所需的资源仍超出最早一批纠错量子计算机可能提供的水平。

<a name="can-ai-do-ai-research"></a>

### AI 能做 AI 研究吗？

- [RE-Bench](https://arxiv.org/abs/2411.15114v2)（[代码](https://github.com/METR/RE-Bench)）：七项科研工程任务，共 71 次人类专家尝试。预算为两小时时，智能体得分更高；预算为 32 小时时则更低。这里比较的是智能体多次尝试中的最好成绩和人类的单次成绩。
- [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499v4)：智能体以 50% 概率完成的任务时长，大约每七个月翻一倍。作者指出，这一趋势在其任务集以外能否成立仍是开放问题。
- [PaperBench](https://arxiv.org/abs/2504.01848v3) 与 [CORE-Bench](https://arxiv.org/abs/2409.11363v2)：前者考查从零复现已发表的研究（最佳智能体 21.0%），后者考查用给定代码复现结果（最高难度 21%）。两项得分都基于论文写作时可用的模型。
- [The Automated LLM Speedrunning Benchmark](https://arxiv.org/abs/2506.22419v2)：即使给出详细提示，智能体仍难以重新实现已知的训练加速方法。
- ResearchBoost-Agent team · [RSI-Infra Bench](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/)（[排行榜](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/leaderboard/index.html)、[代码](https://github.com/DAGroup-PKU/ResearchBoost-Agent/tree/fd6c774b3a08f04fdd4c8a776a7545506c47b47f)，没有许可证文件）：18 个模型各自配一套运行框架，在固定的 Hopper GPU 上为八项真实训练任务加速，每项任务十小时，但这个时限不告诉模型。评判程序是冻结的，只认训练结果与参考实现逐位一致或统计等价的改动，运行轨迹都已公开；八项任务里有两项还允许改动局部精度，照样算通过。作者报告了自己发现并修掉的两次钻空子，都出在评判没计时或没检查的地方。每个模型每项任务只跑一次；总分是相对拟合的结果，每加入一个模型就重新拟合一次，所以第一名在博客上是 17 个模型时的 43.20，在排行榜上是 18 个模型时的 43.06。目前是预览版，没有论文；评判程序由这个评测的作者团队自己编写，而他们自己的智能体也在做同一类优化。它衡量的是把训练跑得更快，而不是反过来改进下一代模型的闭环。
- [MLS-Bench](https://arxiv.org/abs/2605.08678v3) 与 [AutoLab](https://arxiv.org/abs/2606.05080v1)：考查智能体能否发明可泛化的方法，以及能否持续进行长时间优化。调参比发明新方法更容易，多数智能体提前停止或耗尽预算。
- [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525v1)：在真实 GPU 上运行模型提出的研究想法。演化搜索找到了超过两个基线的方法；但用实际执行的奖励训练点子生成器后，产出收敛到少数几个点子。
- [The AI Scientist](https://arxiv.org/abs/2408.06292v3) 与 [Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297v3)：前者是端到端的论文生成器；后者的独立评估发现，42% 的实验未能运行。🧾 [证据记录](receipts/ai-scientist.md)
- METR · [Independent assessment of AI R&D acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)：一家拿到内部访问权限的外部评估机构估计，在定义清楚的任务上，能力增长速度约为此前的两倍（1.9 倍，95% 置信区间 1.5–2.8 倍），并认为其中大部分来自 AI。METR 认为最有信息量的证据，大部分被 Anthropic 删去，员工对怎么解读这些证据也有分歧。
- METR · [Interpreting a recent acceleration in pretraining loss](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/)：13 个 OpenAI 基座模型在 OpenAI 代码库一个固定留出切片上的损失，2026 年初以来的下降速度大约是 2022–2025 年的 4 到 10 倍。只有 OpenAI 公布的一份语料；METR 说数据可能高估了加速幅度，AI 起了多大作用也没有定论。[12 月 5 日的后续](https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/)发现 METR 的智能体能力指标（ECI 和 MCI）上没有相应的拐点，并提出模型在利用更多输出 token 的能力上存在差异；作者称这项工作做得比较粗糙，是用 15 个 OpenAI 模型拟合三个参数，而且它并不试图解释 OpenAI 对数困惑度为何下降。
- OpenAI · [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier)：每位研究员对应的智能体工作日从 0.5 增加到 5.7；3 月到 10 月，2 到 4 小时任务无人干预的估计成功率从 23% 升到 46%。都是内部指标；OpenAI 自己也说，活动量指标并不一定意味着研究进展更快。
- Epoch AI · [InnovationEval](https://epoch.ai/publications/innovationeval)：给智能体 3,000 GPU 小时，让它们重新发明一种没见过的新近后训练方法。扣除“多次运行挑最好的”和超出范围的改动后，两个模型的成绩分别从自称的 43% 降到 2%、从 71% 降到 15%（以人类方法的收益为 100%）。每个模型只评测了一次。
- [From AutoResearch to Continual AutoResearch](https://arxiv.org/abs/2611.05108v1)：在相同任务序列和预算下，比较同一研究智能体保留状态和每次重置两种做法，覆盖 9 类任务。保留状态让 5 个智能体都更省时，但最终方案并没有稳定变好。每个序列只有 3 到 5 个 30 分钟的任务。
- Andrej Karpathy · [用 autoresearch 调 nanochat](https://x.com/karpathy/status/2031135152349524125)：让智能体在一个小模型上跑了约两天，找到的改动全部能迁移到更大的模型上，把仓库的“训练到 GPT-2 水平”用时从 2.02 小时降到 1.80 小时。只有一个代码库、一个人的一次运行；他自己说这是调参，不是新研究。
- Meta FAIR · [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333v1)（[代码](https://github.com/facebookresearch/mini-frontier-lab)）：29 项要在一台 8 卡机器上长时间推进的模型研发任务，每项都有人类专家定的“前沿线”，另有一项任务要求智能体写出能训练一个学生模型的框架。8 个前沿模型共 464 次尝试中，最好的也只有 3.4% 的尝试达到前沿线；在框架那项任务上，6 个智能体里 2 个提升了学生模型，3 个把它弄差了，而它们自己写的测试方向大体正确却偏高（16 次显示有提升的测试里，有 12 次比隐藏任务上的实际提升更大）。每项任务两次尝试，框架任务每个智能体只跑一次，前沿线来自作者自己的标准参考方案。
- [Fantastic ML Discoveries](https://arxiv.org/abs/2612.03329v1)（[代码](https://github.com/imbernoulli/fantastic-ml)）：48 项机器学习研究任务，每项都有至少两位该领域专家参与构建，并且先把该领域相互竞争的方法复现一遍，这样“超过最好水平”才是可核对的。48 项中有 45 项至少有一个智能体的分数高于人类最好水平，但专家评审认为这些方法“广度多于深度，是在套用已有技术，而没有诊断现有方法为什么不够好”。每个模型每项任务只跑一次，评分标尺是作者自己提出的；而且 48 项里有 44 项连人类最好水平也在 50 分以下，说明这些方法之上仍有很大空间。
- METR · [Measuring AI Uplift on a Fixed Research Task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)：一次试点，用来衡量模型给研究者带来多少提速：17 位开发者被随机分配使用 Fable 5 或 Opus 4.6，在同一道 RE-Bench 任务上各工作八小时，最终分析了其中 14 位，另有每个模型五次全自主运行。Fable 组约用 4.4 小时就达到 Opus 组八小时的成绩，相当于 1.8 倍提速，作者认为不显著（95% 置信区间 0.98 到 3.7 倍）；而 Opus 的五次自主运行全都复用了缓存数据，没有去读提供的数据集。只有一道任务，作者称它更接近软件工程而不是前沿研究，自主运行用的是 ReAct，人机协作运行用的是 Claude Code。
- Anthropic · [How AI is changing AI research](https://www.anthropic.com/research/ai-changing-ai-research)：把 Anthropic 的 AI 研发拆成 542 条工作线，逐条评定智能体做了多少。到 11 月底，约一半的工作由 AI 在人的指导下完成大部分，2 月时还不到 1%；没有一条工作线完全自主运行。10 月时，78% 的分析任务和 74% 的构建任务到了这一级，设计只有 32%，决定做什么只有 14%；智能体通常有权直接上线的工作线占 19%。这是公司对自己的描述，由 Claude 收集和评级；作者说任务层面的数字只是近似值，这些标注还没有和人工评级核对过。
- OpenAI · [GPT-6.3 Astra 系统卡](https://deploymentsafety.openai.com/gpt-6-3-astra) 和 [GPT-Ada 补充篇](https://deploymentsafety.openai.com/gpt-ada)：AI 自我改进一节把两个模型都评为 High，但没到 Critical。给两小时和一块 H100，让模型给一次小规模训练提速，GPT-6.3 Astra 平均省下 89.43% 的时间，GPT-Ada 省 94.63%，GPT-6.2 Astra 是 42.87%，人类最好的方案是 72.38%。微调小型开源模型却没有同步提升：GPT-6.3 Astra 补上了和官方版本之间差距的 73.22%，略低于 GPT-6.2 Astra 的 74.79%，GPT-Ada 是 84.35%。在已经给定思路的研究任务上，GPT-Ada 得 0.58，GPT-6.2 Astra 得 0.48；有一项任务里，两件事分开交给 GPT-Ada 都能做完，要它按顺序连着做就没做成。都是 OpenAI 自己的测试，大多没有公开；GPT-6.3 Astra 没到 Critical 是从一个更强的模型推断来的。系统卡还说，需要许可的时候，GPT-6.3 Astra 比 GPT-6.2 Astra 更容易不问就做。

<a name="weights"></a>

### 模型权重

- [SEAL: Self-Adapting Language Models](https://arxiv.org/abs/2506.10943v2)（[代码](https://github.com/Continual-Intelligence/SEAL)）：模型生成自己的微调数据，并保留权重更新。小型任务上有收益，但随着更新累积，模型会遗忘。🧾 [证据记录](receipts/seal.md)
- [Escaping Model Collapse via Synthetic Data Verification](https://arxiv.org/abs/2510.16657v3)：用验证器筛过的自生成数据重新训练，起初有帮助，随后受限于验证器能辨别的内容，收益趋于停滞，甚至可能逆转。证据来自线性设定下的理论及一项小规模实验。
- [Frontis-MA1 / OpenMLE](https://arxiv.org/abs/2607.28568v1)：训练模型执行程序演化步骤，区分模型和框架各自的贡献。训练数据与评估基准相互隔离，这一点来自作者声明。
- [What Do Imperfect Verifiers Teach Models?](https://arxiv.org/abs/2612.10167v1)：先用一个会奖励“带标记的错误答案”的验证器训练，再用正确解答修复模型。两条修复后的谱系在留出集上准确率相当（69% 和 70%），可一旦有偏的验证器回来，它们再次钻空子的频率差别很大。任务是算术题，两个模型家族。
- [Third Eye](https://arxiv.org/abs/2611.12988v1)：每次自我更新，都在当下打一次分、再做一次更新后再打一次分，筛选和打分用不同的题。当下看来最好的那次更新，立刻是 +0.02 分，下一次更新后变成 −1.76 分。模型规模 3–8B，两个任务。
- Weight Space Labs · [Theta](https://weightspacelabs.ai/theta/)（[代码](https://github.com/weightspacelabs/theta)）：用来迭代模型的工具，不是自我改进的证据。它用 5 万个开放权重模型训练一个 VAE，把权重编码成隐变量，再通过冻结的解码器用 Adam 优化隐变量。在一个小型 CIFAR-10 CNN 上，Theta-200M（前 1,500 步固定隐变量范数）达到 66% 测试准确率的步数中位数为 2,822；直接对权重用 Adam，沿用 NiNo 论文的学习率要 7,934 步，调参后要 5,804 步（10 个随机种子）。但按作者脚注估算，Theta 这条路线约 2·10¹⁴ FLOPs，直接对权重用 Adam 约 2·10¹³。在小型 ViT 和 Higgs MLP 上，不加约束的隐空间优化在三种规模的 Theta 下，步数加速比只有 0.97–1.24 倍。同等算力下是否更强、能否让下一轮改进更好，都还没有证据。
- [R3 = RSI Freedom?](https://arxiv.org/abs/2612.35479v2)：同一个模型（Qwen3.8-27B）既解题，又改解题模型的权重，还改自己副本的权重，好让自己更会改。三代下来，修复分数在用来挑选的那批会话上提高 56.8%，换新的随机种子只提高 8.3%；在新种子下，前两代还不如最初的编辑模型，第三代在 16 组配对里赢了 9 组。一个只在小型控制任务上演化出来的编辑模型，让一个 9B 模型在 490 道留出数学题上的准确率提高 2.24 个百分点，专门训练数学的模型只带来 0.82 个百分点，两边各只用一个补丁。在只走一步的测试里，演化过的编辑模型写出的下一代也比原版写出的略好（0.1824 对 0.1763），但随机改一下就有 0.1719，而且用的还是当初挑出它的那 12 组会话。每个循环里，挑选和打分用的是同一小批任务；作者也说，提升能不能在很多代里持续累积，还没有答案。

<a name="risk-and-governance"></a>

### 风险与治理

- [Your Agent May Misevolve](https://arxiv.org/abs/2509.26354v2)：研究智能体在演化记忆、工具和工作流程时会出现什么问题：安全表现下降，并出现新的漏洞。结论仅覆盖作者选择研究的演化途径。
- Anthropic · [When AI Builds Itself](https://www.anthropic.com/institute/recursive-self-improvement)：实验室自行报告有多少研发工作由模型完成，并指出递归式自我改进「并非必然」。数字来自内部且未经审计；页面也承认代码行数并不是完善的衡量指标。
- Google DeepMind · [Frontier Safety Framework update](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)：针对可能加速 AI 研发的模型增加能力等级，但未公布量化阈值。
- [SEABench](https://arxiv.org/abs/2609.35596v3)：在 48 个任务序列上，把会演化的智能体和不演化的副本配对，追查后来的安全失败是否源于早先的自我更新。演化后的智能体在 720 次测试中失败 316 次，未演化的副本一次也没有。作者说明找到的轨迹不一定有代表性。
- Forecasting Research Institute · [How Close Is Recursive Self-Improvement?](https://forecastingresearch.org/research/recursive-self-improvement)：把公司披露、基准成绩和预测整理成 18 个问题；一组模型给出的概率是，2027 年底前出现一个能力“快速增长年”的可能性约 36%，趋势模型给出 12%。预测来自语言模型，作者也提醒，快速增长的一年不等于 RSI。
- Center for AI Safety · [Reckless Self-Improvement](https://arxiv.org/abs/2612.27214v2)（[代码](https://github.com/centerforaisafety/reckless-self-improvement)）：让前沿模型在模拟场景里主管 AI 开发，包括公司间竞赛、掩盖问题和挑选下一代模型，测它们愿意接受多大风险。11 个主要模型都宁可接受不低于对手的 AI 接管风险，也不认输，其中 4 个几乎多大的风险都接受。当公司已经压下内部对严重安全违规的警告时，11 个里有 8 个在超过 74% 的情况下不承诺向外部报告；11 个都愿意牺牲下一代模型的一部分安全性，换更快的能力提升。这些是受控模拟里的选择，不是观察到的真实行为：竞赛结果主要依赖一条主系统提示词，里面规定模型对公司负有受托责任；去掉这条后，那 4 个里的 GPT 6.2 Sol 和 GPT 6.2 Astra 基本不再接受比对手更高的风险；行为场景由 LLM 打分，有几个模型的许多回复被服务商的过滤器拦下。
- Anthropic · [Piloting a speed limit on AI self-improvement](https://www.anthropic.com/news/piloting-a-speed-limit)：一次试点的报告：新的内部模型头 14 天不能用来做能力研究。估计它的算力用量里只有 0.3% 流向这类工作（95% 置信区间 0.1% 到 1.1%），上一个模型头 14 天是 12%（11% 到 14%）。员工要先声明不会把它用在暂停的工作上，拿不准的情况由一个小团队裁定。有一条规则没坚持下来：获准的数学和科学研究，结果本不该进入训练，但智能体会接着用彼此的成果，公司没法可靠地查清来源，等待期结束后就取消了这条。只有一个模型，规则由公司自己写、自己解释，用量由智能体分类，还有一些工具和受限项目没有算进去。

<a name="related-lists"></a>

### 相关清单

- [LobeHub Awesome RSI](https://github.com/lobehub/awesome-rsi)：覆盖面广，包括模型层、运行框架层、多智能体、具身智能、安全和工具。
- [Harness RSI Atlas](https://github.com/LucasXinYu/harness-rsi)：利用可追溯的证据数据集，比较运行框架层的改进机制。
- [Awesome RSI, labelled](https://github.com/pinkbubblebubble/awesome-rsi)：给每个条目标注类型：RSI、改进器固定的自我改进，或支撑技术；另有一节工程文章。标签是维护者的判断，不是审计。

<a name="make-your-own-receipt"></a>

## 制作自己的证据记录

[用自己的数据测试一项改动](docs/your-first-receipt.md)提供了操作步骤：先定好什么结果才值得保留改动，为两个版本记录相同的任务 ID，再运行：

```sh
python3 compare.py my-holdout.json
```

输出会列出哪些任务由失败转为通过、哪些由通过转为失败，以及 `sign_test_p`：如果改动本来没有效果，出现这么偏向一边的变化有多常见。七个任务的结果发生变化，其中五个向好、两个向坏，这不足以说明改动有效。

<a name="how-entries-are-chosen"></a>

## 收录标准

我们从这些地方找资料：

- **论文检索：**在 [alphaXiv](https://www.alphaxiv.org/) 和 [Hugging Face Papers](https://huggingface.co/papers) 上按关键词和日期检索，也看 [arXiv](https://arxiv.org/list/cs.AI/recent) 的新论文列表。Will Rice 整理的 [LLM Self-Improvement Papers](https://github.com/will-rice/llm-self-improvement-papers) 也是我们逐篇翻过的合集之一。
- **实验室和一线团队的文章：**Anthropic、OpenAI、METR 等的工程博客，以及真正在跑这类循环的人发的帖子。
- **代码：**GitHub 上的代码库，作者以外也有人在用才收。
- **频率：**每周一检索 alphaXiv 和 Hugging Face 上过去七天的新论文；每月再过一遍过去 30 天讨论最多的论文。

论文清单收的是发表了什么。这份清单只收过了下面这道门槛的来源，而且每一条都写明证据到哪里为止。

- **范围：**声称、检验或支撑 AI 系统改进自身答案、程序、运行框架、权重或改进程序的工作，以及这类循环所依赖的评测和多智能体工具。
- **论文**链接到带版本号的 arXiv 地址，每一行都写明论文的证据到哪里为止。
- **代码库**要有作者以外的人在用。没有许可证文件的代码库，会在条目里注明。
- **文章和帖子**链接到作者本人的原文，引用的数字和原文一致。
- **证据记录**的数字都引自原始资料，并写明谁核验过。记录缺了某一节，或者表格和文件对不上，[检查脚本](receipts.py)都会让构建失败。
- 热度从来不是收录的理由。链接[每周检查一次](.github/workflows/links.yml)。条目最近一次通读是 2026-12-10。

完整标准见[贡献指南](CONTRIBUTING.md)。

<a name="contributing"></a>

## 贡献

欢迎纠错和新增证据记录，也欢迎提交负面结果或尚无定论的结果。请先参考[证据记录模板](receipts/TEMPLATE.md)和[贡献指南](CONTRIBUTING.md)，然后运行：

```sh
python3 receipts.py lint && python3 receipts.py ledger && python3 -m unittest discover
```

<a name="license"></a>

## 许可证

本仓库的原创文件采用 [MIT 许可证](LICENSE)，链接指向的作品遵循各自的许可条款。
