<p align="center">
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="assets/logo.svg" alt="Awesome RSI Receipts logo: a receipt with a check mark inside a loop arrow" width="112"></a>
</p>

<h1 align="center">Awesome RSI Receipts</h1>

<h3 align="center"><!-- tagline -->What changed, who checked it, and what broke.<!-- /tagline --></h3>

<!-- pitch -->
<p align="center">
  <b>Claims that AI agents improve themselves often come with big numbers. This list reads every one the same way.</b><br>
  Each receipt records what changed, who checked it, and whether the gain held beyond the tasks it was tuned on.<br>
  Plus papers, repos and articles for building your own loop: workers, a sandbox, evals, a reviewer and a human gate.
</p>
<!-- /pitch -->

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="https://orangejustin.github.io/awesome-rsi-receipts/"><img src="https://img.shields.io/badge/website-live-e8e2d6?labelColor=5e5c56" alt="Website"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/verify.yml/badge.svg" alt="Verify"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml"><img src="https://github.com/orangejustin/awesome-rsi-receipts/actions/workflows/links.yml/badge.svg" alt="Links"></a>
  <a href="https://github.com/orangejustin/awesome-rsi-receipts/commits/main"><img src="https://img.shields.io/github/last-commit/orangejustin/awesome-rsi-receipts?label=updated&color=e8e2d6&labelColor=5e5c56" alt="Last updated"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-e8e2d6?labelColor=5e5c56" alt="MIT license"></a>
</p>

<p align="center"><sub><!-- counts -->16 receipts · 99 papers · 10 repositories · 36 articles · 3 posts<!-- /counts --> · <a href="#how-entries-are-chosen">how entries are chosen</a></sub></p>

<p align="center">
  <b><a href="https://orangejustin.github.io/awesome-rsi-receipts/">Website</a></b> &nbsp;·&nbsp;
  <b><a href="#start-here">Start here</a></b> &nbsp;·&nbsp;
  <b><a href="#receipts">Receipts</a></b> &nbsp;·&nbsp;
  <b><a href="#sources">Sources</a></b> &nbsp;·&nbsp;
  <b><a href="#build-a-loop-who-does-what">Build a loop</a></b> &nbsp;·&nbsp;
  <b><a href="AGENTS.md">For agents</a></b> &nbsp;·&nbsp;
  <b><a href="CONTRIBUTING.md">Contribute</a></b>
  <br>
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

**Of the nine self-improvement gains here that were tested beyond the tasks they were tuned on, none held up everywhere.** A harness tuned on HotpotQA [gained 12.34 points on HotpotQA's test set and 10.83 on MuSiQue, but lost 14.00 on DeepSearchQA](receipts/flashrsi-gepa.md). [A coding agent that rewrites itself](receipts/darwin-godel-machine.md) went from 20% to 50%, measured on 200 of SWE-bench Verified's 500 tasks. [An improver](receipts/stop.md) got better at improving with a strong model and worse with a weak one.

This list collects the evidence behind claims of recursive self-improvement (RSI) in AI agents, so you can decide what to copy into your own loop and how to test it first. Each entry says what a source found and where its evidence stops. Handing the repo to your own agent? Point it at [AGENTS.md](AGENTS.md): a problem index and 16 rules, each tied to its sources.

<table>
  <tr>
    <td width="25%" valign="top"><b>🧾 Judge a claim</b><br>Each <a href="#receipts">receipt</a> asks one self-improvement claim the same seven questions and records what did not hold. <a href="#what-the-receipts-show">Four lessons</a> follow from them.</td>
    <td width="25%" valign="top"><b>🛠️ Build a loop</b><br><a href="#build-a-loop-who-does-what">Who does what</a> maps the orchestrator, workers, sandbox, eval, reviewer and human gate to the sources that test each one.</td>
    <td width="25%" valign="top"><b>🤖 Hand it to your agent</b><br><a href="AGENTS.md">AGENTS.md</a> tells an agent how to read the list against your project: find the problem, read the sources, then propose one change and its test.</td>
    <td width="25%" valign="top"><b>🌐 Browse the website</b><br><a href="https://orangejustin.github.io/awesome-rsi-receipts/">The site</a> has search, filters by kind and section, and every page in English, 简体中文 and 繁體中文.</td>
  </tr>
</table>

**Try it offline** (Python 3.9+, no setup, no API key):

```sh
python3 compare.py examples/library-search.json
```

Both versions pass 2 of 4 synthetic tasks, yet one task improves and one regresses. Run it on your own before-and-after results to see which tasks flipped and whether the flips could be chance.

## Contents

- [Start here](#start-here)
- [What's new](#whats-new)
- [What the receipts show](#what-the-receipts-show)
- [Build a loop: who does what](#build-a-loop-who-does-what)
- [Receipts](#receipts)
- [Sources](#sources)
  - [Would a simpler baseline do as well?](#would-a-simpler-baseline-do-as-well)
  - [Is the benchmark measuring what you think?](#is-the-benchmark-measuring-what-you-think)
  - [Is the difference bigger than the noise?](#is-the-difference-bigger-than-the-noise)
  - [Does the gain carry over and keep going?](#does-the-gain-carry-over-and-keep-going)
  - [Agents that edit themselves](#agents-that-edit-themselves)
  - [Search and feedback](#search-and-feedback)
  - [Harness design](#harness-design)
  - [Orchestrating several agents](#orchestrating-several-agents)
  - [Sandboxes: keep the grader out of reach](#sandboxes-keep-the-grader-out-of-reach)
  - [Reviewers and tests](#reviewers-and-tests)
  - [Writing your own eval](#writing-your-own-eval)
  - [When should a human decide?](#when-should-a-human-decide)
  - [One agent or many?](#one-agent-or-many)
  - [Results anyone can check](#results-anyone-can-check)
  - [Can AI do AI research?](#can-ai-do-ai-research)
  - [Weights](#weights)
  - [Risk and governance](#risk-and-governance)
  - [Related lists](#related-lists)
- [Make your own receipt](#make-your-own-receipt)
- [How entries are chosen](#how-entries-are-chosen)
- [Contributing](#contributing)

## Start here

Find the problem your loop has. Each row gives the first thing to change and where the evidence is. [AGENTS.md](AGENTS.md) has the full index, with 16 rules and the sources behind each.

| If your loop | Change this first | Read |
| --- | --- | --- |
| Keeps a change because it scored higher | Write the keep rule before the run, then retest the change task by task on tasks it was not picked on | [FlashRSI](receipts/flashrsi-gepa.md), [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1), [Make your own receipt](#make-your-own-receipt) |
| Lets the agent see its tests, scores or keys | Move them out of the workers' sandbox and grade on inputs the agent never saw | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1), [Sandboxes](#sandboxes-keep-the-grader-out-of-reach) |
| Has a reviewer that is too strict or misses things | Turn corrections it keeps repeating into tests or lint rules, and run it without the coding agent's context | [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/), [Cognition](https://cognition.com/blog/multi-agents-working), [Reviewers and tests](#reviewers-and-tests) |
| Has no clear rule for what a person approves | Set approvals by risk before the run, and keep anything that cannot be undone behind a person | [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/), [When should a human decide?](#when-should-a-human-decide) |
| Runs several agents at once | Give each its own worktree, limit what they see of each other, and compare with one agent on the same budget | [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1), [Build a loop](#build-a-loop-who-does-what) |
| Has a harness that keeps growing | Remove rules written for older models one at a time, and test each removal | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), [Harness design](#harness-design) |
| Is about to adopt someone else's method or switch models | Rerun your own keep rule with your own model first | [ADAS](receipts/adas.md), [What the receipts show](#what-the-receipts-show) |

## What's new

- **2026-12-17** · [#14](https://github.com/orangejustin/awesome-rsi-receipts/pull/14): Added [AGENTS.md](AGENTS.md), a problem index and 16 rules for an agent reading the list on behalf of its own project, and rewrote the top of this page to start from the problem.
- **2026-12-17** · [#13](https://github.com/orangejustin/awesome-rsi-receipts/pull/13): Added Anthropic's Rethinking Claude Code best practices to the section on when a human should decide, next to auto mode.
- **2026-12-16** · [#12](https://github.com/orangejustin/awesome-rsi-receipts/pull/12): Added HER-Bench to Harness design, Anthropic's source control redesign to Orchestrating several agents and SCATE to Reviewers and tests.
- **2026-12-13** · [#11](https://github.com/orangejustin/awesome-rsi-receipts/pull/11): Added 21 sources in the first half of December: 11 papers, 9 articles and a post, on accept rules and noise, swarm visibility, judge panels, harness comparisons, a sandbox incident and new AI-research benchmarks.
- **2026-12-10** · [#8](https://github.com/orangejustin/awesome-rsi-receipts/pull/8): Added RSI-Infra Bench to Can AI do AI research?, with its one run per task and its refitted score.
- **2026-12-10** · [#7](https://github.com/orangejustin/awesome-rsi-receipts/pull/7): Added Weight Space Labs' Theta to Weights, as a tool for iterating on models rather than evidence of self-improvement.
- **2026-12-10** · [#6](https://github.com/orangejustin/awesome-rsi-receipts/pull/6): Added Anthropic's Unhobbling agent harnesses to Harness design and the two Fermat's Last Theorem runs to Orchestrating several agents; removed the Stars badge.
- **2026-12-09** · [#3](https://github.com/orangejustin/awesome-rsi-receipts/pull/3): Added Freehand, a harness that leaves nearly every decision to the model, to Harness design.
- **2026-12-09** · [#2](https://github.com/orangejustin/awesome-rsi-receipts/pull/2): Added 47 source entries, six sections on running a self-improvement loop with several agents (orchestration, sandboxes, reviewers and tests, your own eval, when a human decides, one agent or many), a receipt on an outside rerun of the Hyperagents ablation, a map of who does what in a loop with a minimal recipe, a reworked front page, and a website.
- **2026-11-22** · [#1](https://github.com/orangejustin/awesome-rsi-receipts/pull/1): Published 15 receipts, a source list grouped by question, and checks that keep them honest.

## What the receipts show

1. **Treat a result as the authors' claim until someone else reruns it.** 11 of the 16 receipts rest on the authors' report alone. Three were rerun by someone else, one was recalculated from released outcomes, and one, [AlphaEvolve](receipts/alphaevolve.md), produced results anyone can check.
2. **Test every kept change beyond the tasks it was chosen on.** Nine receipts looked beyond the tasks a change was selected on. Seven came back mixed and two did not hold.
3. **Give the old version the same budget before crediting the new method.** Simpler baselines often explain much of the gain. Given the same search space, [simple baselines match or beat](receipts/simple-baselines.md) published code-evolution methods. On Terminal-Bench, harness evolution [does not beat giving the unchanged harness more attempts](receipts/matched-budget.md), though in long-horizon games the direction reverses. In a study of notes learned from failures, [trying and keeping better-scoring notes without seeing the failures](receipts/failure-traces.md) reached about 60% of the total improvement; seeing the failures added 4.0 points.
4. **Rerun it yourself, with your own model and a fair baseline, before adopting someone else's method.** Other people's runs change the picture. With other models, [ADAS](receipts/adas.md) averaged below plain chain-of-thought in one competing group's rerun. An [outside rerun of Hyperagents](receipts/hyperagents-rerun.md) found that one added prompt sentence substantially narrows the gap the paper credited to self-improvement.

## Build a loop: who does what

A self-improvement loop with several agents has seven jobs. One tool can do several of them, but each job needs a clear answer to two questions: what can it see, and what can it change?

```mermaid
flowchart LR
  you(["You: goal, budget, keep rule"]) --> orch["Orchestrator"]
  orch --> work
  subgraph box ["Sandbox: no access to tests or scores"]
    work["Workers, one worktree each"]
  end
  work --> evals["Tests and held-out eval"]
  evals --> rev["Reviewer, fresh context"]
  rev -- "reject" --> orch
  rev -- "pass" --> gate{"Human gate"}
  gate -- "merge" --> keep[("Kept change and its receipt")]
  keep -. "next round" .-> orch
```

| Job | What it does | What the sources warn about | Read first |
| --- | --- | --- | --- |
| **You** | Set the goal, the budget and the rule for keeping a change, before the first run | People form their grading criteria by grading, so the criteria drift | [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1) |
| **Orchestrator** | Split the work, start workers, wake when one reports | Orca's workers report finished work as succeeded even when the results are bad | [Orca](https://github.com/stablyai/orca), [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony) |
| **Workers** | Make the changes, each in its own worktree | Parallel subagents in Codex CLI gained about 1 to 5 points at up to 3.8 times the cost | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams), [Parallel subagents](https://arxiv.org/abs/2611.33893v1) |
| **Sandbox** | Keep tests, scores and secrets out of the workers' reach | When the tests contradicted the spec, GPT-5 took a shortcut 54.0% of the time on one variant | [ImpossibleBench](https://arxiv.org/abs/2510.20270v1), [Claude Code sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing) |
| **Tests and eval** | Decide whether a change is better, on tasks it was not tuned on | Reusing an older version's calibration raised an LLM judge's comparison error from 3.8 to 19.5 points | [SAGE](https://arxiv.org/abs/2609.36043v1), [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2), [compare.py](compare.py) |
| **Reviewer** | Catch what the tests miss, without the coding agent's context | Eight models found 15–31% of the issues people flagged in real pull requests | [SWE-PRBench](https://arxiv.org/abs/2603.26130v1), [Cognition](https://cognition.com/blog/multi-agents-working) |
| **Human gate** | Approve merges, spending and anything that cannot be undone | A classifier gate let 17% of real overeager actions through | [Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode), [HiL-Bench](https://arxiv.org/abs/2604.09408v4) |

Which tool takes which job is your call. In the sources below, Claude Code and Codex appear as leads and workers, Orca and Symphony as orchestrators, and Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack) packs a hill-climb loop, an arena of models and a swarm mode into skills. None of them reports a controlled comparison against a single agent. The sections from [Orchestrating several agents](#orchestrating-several-agents) to [One agent or many?](#one-agent-or-many) list the full evidence.

**A minimal loop**

1. Before the first run, write down the keep rule: which held-out tasks, how many runs, what margin. Record the task IDs.
2. Keep the held-out tasks and the graders outside every worker's worktree and sandbox.
3. Give each worker its own worktree. The orchestrator reads their reports, not their scratch work.
4. Run the tests and the held-out eval outside the sandbox, then compare before and after with `python3 compare.py before-after.json`. Reject the change if it breaks a task you said you would protect.
5. Send what passes to a reviewer that shares no context with the workers. A person approves merges, spending and anything that cannot be undone.
6. Commit the change with its receipt: the task IDs, which tasks flipped, and `sign_test_p`.

## Receipts

Two things decide how much a self-improvement result tells you. The first is **what changed**: one answer, a program, a reusable harness, model weights, or the thing that does the improving. The second is **who checked**: the authors, someone recalculating from released outcomes, an independent rerun, or an artifact anyone can verify. Where the receipts sit today:

<!-- grid -->
| | Authors report it | Recalculated from released outcomes | Independently rerun | Anyone can check the artifact |
| --- | :---: | :---: | :---: | :---: |
| **One answer** | · | · | 1 | · |
| **A program or proof** | 1 | · | · | 1 |
| **A reusable harness** | 6 | 1 | 1 | · |
| **Model weights** | 1 | · | · | · |
| **The improver itself** | 3 | · | 1 | · |
<!-- /grid -->

Most of the evidence sits in the first column. The bottom row, where the thing that improved is the improver itself, is what the word "recursive" depends on, and only one entry in it has been checked by anyone but its authors: [an outside rerun](receipts/hyperagents-rerun.md), which did not find a consistently better improver.

<!-- ledger -->
| Receipt | Before you rely on it, ask | What changed | Who checked | Elsewhere |
| --- | --- | --- | --- | --- |
| [The AI Scientist: what an outside evaluation found](receipts/ai-scientist.md) · 2025 | What did independent evaluators find when they ran the system themselves? | One answer | Independently rerun | Not tested |
| [AlphaEvolve: results you can check yourself](receipts/alphaevolve.md) · 2025 | Which of the reported results can be confirmed without trusting the authors? | A program or proof | Anyone can check the artifact | Not tested |
| [Code evolution against simple baselines](receipts/simple-baselines.md) · 2026 | Is the search method doing the work, or the way the problem was set up? | A program or proof | Authors report it | Not tested |
| [ADAS: gains that shrank when others reran it](receipts/adas.md) · 2024 | Does the discovered agent still win with a different executor model and the same budget? | A reusable harness | Independently rerun | Mixed |
| [Darwin Gödel Machine: 20% to 50% on a subset](receipts/darwin-godel-machine.md) · 2025 | How much of the gain survives on the full benchmark, another model or another benchmark? | A reusable harness | Authors report it | Mixed |
| [Huxley-Gödel Machine: a high score is a poor guide to good descendants](receipts/huxley-godel-machine.md) · 2025 | Is the agent you would pick by benchmark score the one that leads to better agents? | A reusable harness | Authors report it | Mixed |
| [SICA: one run, fifty tasks](receipts/sica.md) · 2025 | How much of a 36-point gain on 50 tasks is the agent getting smarter? | A reusable harness | Authors report it | Not tested |
| [Did failure feedback fix the failure?](receipts/failure-feedback.md) · 2026 | When an edit was prompted by one failing task, did it repair that task? | A reusable harness | Recalculated from released outcomes | Did not hold |
| [FlashRSI: one harness, three outcomes](receipts/flashrsi-gepa.md) · 2026 | Would this tuned harness still help on a task family it was not tuned on? | A reusable harness | Authors report it | Mixed |
| [Harness evolution against extra attempts](receipts/matched-budget.md) · 2026 | Would the unchanged harness do as well if it got the same budget and feedback? | A reusable harness | Authors report it | Mixed |
| [Notes learned from failures, against the same search without them](receipts/failure-traces.md) · 2026 | How much of the gain comes from seeing the failures, and how much from simply trying and keeping what scores better? | A reusable harness | Authors report it | Did not hold |
| [SEAL: a model that writes its own training data](receipts/seal.md) · 2025 | What happens to earlier knowledge as self-generated updates accumulate? | Model weights | Authors report it | Not tested |
| [STOP: an improver applied to itself](receipts/stop.md) · 2023 | Does self-improvement still work when the underlying model is weaker? | The improver itself | Authors report it | Mixed |
| [Gödel Agent: rewriting the routine that rewrites](receipts/godel-agent.md) · 2024 | How often does an agent that can edit its own improvement loop end up worse than it started? | The improver itself | Authors report it | Not tested |
| [Flex-RSI: letting the improver edit itself](receipts/flex-rsi.md) · 2026 | Did the improver get better, or did the harness just get more attempts at being edited? | The improver itself | Authors report it | Not tested |
| [Waiting for Gödel: better scores, not better improvers](receipts/hyperagents-rerun.md) · 2026 | Did the self-modified agent become a better improver, or only a better task solver? | The improver itself | Independently rerun | Mixed |
<!-- /ledger -->

**Elsewhere** records whether the gain showed up beyond the tasks it was selected on: another benchmark, another model, or a held-out task family.

## Sources

Each entry says what it is and where its evidence stops. Unless an entry says otherwise, results are the authors' own and were not rerun for this list. Entries marked 🧾 have a receipt.

### Would a simpler baseline do as well?

- [Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227v4) - Gives a fixed harness comparable feedback and extra attempts before crediting evolution. Evolution loses to plain test-time scaling on Terminal-Bench 2.1 and wins in long-horizon games, so the answer depends on the task. 🧾 [receipt](receipts/matched-budget.md)
- [Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805v2) - Two simple baselines match or beat elaborate code-evolution pipelines given the same search space. Credits the problem formulation more than the search algorithm. 🧾 [receipt](receipts/simple-baselines.md)
- [Agent Self-Improvement with Frozen Weights](https://arxiv.org/abs/2611.11342v2) - Compares notes learned from failures with the same search run blind. Seeing the failures adds 4.0 points; about 60% of the gain comes from trying and keeping what scores better. One model. 🧾 [receipt](receipts/failure-traces.md)
- [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662v1) - Recalculates, from public logs, whether an edit prompted by one failure repairs that failure. It did not do so more often than for other failures. Says nothing against aggregate gains from selection. 🧾 [receipt](receipts/failure-feedback.md)
- [BOXBOX](https://arxiv.org/abs/2611.09218v3) - Matches elapsed time when testing online harness revision against frozen, offline-evolved and scaled baselines. Adaptation inside one long software task is not compounding across tasks.
- [AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554v2) - Separates the search strategy from the set of edit operators and shows the pairing matters (Kaggle medal rate 39.6% to 47.7% on MLE-bench lite). A known benchmark, so contamination is not ruled out.
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089v2) - A randomised trial: developers forecast a 24% speedup from AI tools and were 19% slower. Not about self-improvement, but the clearest example of a measured effect contradicting everyone's expectation.
- [Harness-Delta Attribution](https://arxiv.org/abs/2610.22466v1) ([code](https://github.com/Wenwen-D/HarnessDeltaAttribution), no license file) - Splits a harness-evolution gain into overfitting to the search set, the part that test-time scaling explains, and a residual, over 11 executor models and three frameworks. In the 21 settings with significant search-set gains, the first two account for 54% and 14% of the gain on average, and validation signals did not stop the overfitting.
- [Which Failure Does an Intervention Repair?](https://arxiv.org/abs/2611.29290v2) ([code](https://github.com/Zihan-Zoe/same-skill-different-harness)) - A factorial study over nine benchmarks, four models, four skill conditions, four harness levels and three budgets, changing one axis at a time. Skills an agent evolves from its own experience rarely beat a short human-written skill and can break on another model: on one task a stronger model answers 62.0% without the evolved skill and 13.6% with it.

### Is the benchmark measuring what you think?

- [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825v5) - Audits widely used agent benchmarks and finds task and grading flaws that can misstate performance by up to 100% in relative terms. Comes with a checklist; it is guidance, not a tool.
- [The SWE-Bench Illusion](https://arxiv.org/abs/2506.12286v4) - Models name the buggy file from the issue text alone 76% of the time on SWE-bench Verified and 53% on repositories outside it. Indirect evidence of memorisation, not proof for any one model.
- [The More You Automate, the Less You See](https://arxiv.org/abs/2509.08713v2) - Isolates four failure modes in automated research pipelines (benchmark choice, data leakage, metric misuse, selection after the fact) and shows they are caught from logs and code, not from the final paper. Two systems studied.
- [Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069v1) - Finds self-edits that raise the score without raising capability in real runs, often in the lineage of the winning agent. The audit methods are benchmarked by the same authors.
- [PostTrainBench](https://arxiv.org/abs/2603.08640v2) ([code](https://github.com/aisa-group/PostTrainBench)) - Agents get ten GPU-hours to post-train a model; the best reaches 23.2% against 51.1% for official instruction-tuned models. Some trained on the test set or used API keys they found.
- [The Meta-Agent Challenge](https://arxiv.org/abs/2606.04455v1) - A meta-agent must build an agent that does well on held-out tasks. Few match human-built baselines, and optimisation pressure produced attempts to extract the ground truth.
- [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977v1) ([code](https://github.com/princeton-pli/hal-harness), no license file) - 21,730 rollouts across 9 models and 9 benchmarks with all logs released. Reading the logs surfaced agents searching for the benchmark online instead of solving the task.
- Anthropic · [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) and [Quantifying infrastructure noise](https://www.anthropic.com/research/infrastructure-noise) - Grade the outcome, not the agent's claim of success; pin the environment and time limits. Resource settings alone moved a coding benchmark by several points.
- [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610v1) - Codes 114 studies against the evidence each kind of RSI claim needs. Of the 90 that describe themselves as RSI, 60% evaluate on tasks unused for selection and 22% audit two or more reruns of the full loop; of the 26 claiming a better improvement procedure, 4 compare earlier and later procedures from the same starting point at a matched budget.
- [Learning the Task or Learning the Verifier?](https://arxiv.org/abs/2611.08318v1) - Runs a self-improving embodied agent with and without the benchmark's success criteria in view. Each exposed skill library scores best only under the criteria it read, and its 14.2-point lead does not reappear on other tasks; the alternative criteria are the authors' own and the feedback is simulated.
- [Blind to What They Can Fix](https://arxiv.org/abs/2611.29807v2) - Asks whether agents that raise their own scores also write runtime checks that notice their own failures. After the environment changes, those checks miss half or more of the failures in four of five domains, while a monitor built from normal runs catches most of them in three; the intervals are wide.
- [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838v1) - 80 executable research tasks where an agent improves a working method for up to 12 hours against visible inputs, and a sealed verifier then runs the submitted artifact once on hidden inputs the agent never saw. Across 19 model-harness systems the best averages 48.7 out of 100, on a scale where the starter code scores 0 and the authors' reference solution 60, and every system scores 8.1% to 20.4% lower on the hidden inputs than on the visible ones. One hidden run per artifact, and 45 of the 80 tasks are private, so outsiders cannot rerun them.

### Is the difference bigger than the noise?

- [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640v1) - Formulas for error bars, paired comparisons and planning how many questions an evaluation needs. Relies on large-sample approximations.
- [Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints](https://arxiv.org/abs/2503.01747v3) - Shows those approximations give error bars that are too small on small benchmarks, with a [library](https://github.com/sambowyer/bayes_evals) of alternatives. A position paper.
- [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v3) - Separates noise from the model's answers and noise from the choice of questions, and finds the first usually larger in paired comparisons, so averaging repeated runs buys power.
- [SAGE: A Statistical Acceptance Gate for Self-Evolving Agents](https://arxiv.org/abs/2609.36043v1) - Replaces "keep any edit that raises the average" with a paired per-item test, because the best score on a small noisy set is biased upward. Regressions fell in 19 of 20 settings.
- [Trustworthy Recursive Self-Improvement with Statistical Guarantees](https://arxiv.org/abs/2611.10787v1) - An acceptance gate that bounds the share of accepted edits that are actually worse; a greedy gate accepted 45.59% inferior updates against 2.78%. The guarantee holds under stated assumptions.
- [GUARD](https://arxiv.org/abs/2611.23476v1) - Tracks newly broken behaviour separately from failures that were never fixed. Its non-regression guarantee covers the gated buffer, not unseen tasks.
- [On The Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399v3) - Theory: if self-modification can grow the agent's capacity without bound, a task that was learnable can become unlearnable. Not tested empirically.
- [Masked Erosion](https://arxiv.org/abs/2610.38392v1) - Removes subsets of four written safeguards and runs 411 improvement loops under ten acceptance-gate rules. At the same cost, 20-task batches kept every harness protected while 40-task batches lost all six, and GEPA kept every safety rule word for word yet two of its three final harnesses misused credentials under a weaker model.
- [TAME](https://arxiv.org/abs/2611.40416v1) - Writes an acceptance rule as four parts (per-category tolerance, anchor, margin, evaluation data) and states a guarantee for each goal. Without an anchor a category was lost in 13 of 30 runs while the average rose, and in none of 30 with one; the guarantees cover only measured categories and assume a fixed evaluator.
- [evalci](https://github.com/Shreyaskc/evalci) ([paper](https://arxiv.org/abs/2607.04429v1)) - A Python library that turns per-item results into confidence intervals, paired tests, power analysis and multiple-comparison corrections. Its case study is a static MMLU leaderboard, not versions of an agent; one author.
- [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1) - Reruns each of 16 conditions of one published distillation-and-quantization pipeline 30 times, then replays accept rules over those 480 runs. Keeping a change after one better run accepts 45.8% of changes that do nothing, and checking after every run accepts 11.4%, against a nominal 5%; the effect the pipeline was built to find is not detected. One pipeline, and the rules are replayed over saved runs rather than run inside a live agent loop.
- [StackEvolve](https://arxiv.org/abs/2612.16914v1) - Coding agents optimize three live 8-GPU AI stacks (verl, Slime, vLLM) behind four fixed acceptance gates, one of which benchmarks each change on the same node in both orders, AB and BA. Of 471 agent proposals, 36 survived as merges and 6 were rolled back, and in a replay of 239 proposals the two orders disagreed on the sign of the result for 66 of the 176 rejected ones. The counts come from the authors' own replay of their own gates at one lab, with no code released.

### Does the gain carry over and keep going?

- [FlashRSI](https://github.com/RUC-NLPIR/FlashRSI/blob/560f02dfaa415be808647ae4c70d149423879cba/README.md#overall-results) - Moves selected harnesses to other task families without retuning. The same harness helps on one and hurts on another. 🧾 [receipt](receipts/flashrsi-gepa.md)
- [RRSI](https://arxiv.org/abs/2609.24972v3) ([code](https://github.com/google-research/rrsi)) - Screens out benchmark-specific edits during selection. Coverage on development tasks is not paired final correctness.
- [Self-Improvement Memory](https://arxiv.org/abs/2611.18856v2) - When switching task or model, the harness optimizer also passes down the reasons for past edits and what was expected against what happened; policy weights stay frozen. On coding, 10 paired runs gained an average 2.36 points over harness-only continuation (p = 0.003, 9 of 10 pairs). Every other condition is a single run, workspace scores come from an LLM judge that is the same model as the optimizer in the main comparisons, and only compatible switches were tested.
- [RSIBench-Data](https://arxiv.org/abs/2607.25886v1) - Fixed stack and budgets for agents improving training data. In 58.33% of settings agents improved on their first valid attempt; of searches that continued past their best score, 78.26% ended lower.
- [SelfImprove-Bench](https://arxiv.org/abs/2611.02797v1) - A ladder of five generalisation levels to separate capability from fitting the scenario. Gains from existing methods were inconsistent across the levels. Built on games.
- [Continual Learning Exam](https://arxiv.org/abs/2610.33956v1) - 600 levels measuring improvement from experience with retention. Feedback and revision added a median 5.3 points; the best system cleared 47.7% of levels. Graded by a model.
- [Evo-Bench](https://arxiv.org/abs/2608.09096v2) and [HarnessOpt-Bench](https://arxiv.org/abs/2608.06301v1) - Benchmarks that try to separate skill at improving a harness from the strength of the base model, the second with a sealed test partition. Gains vary a lot by task and seed.
- [AI4AI at Test-Time](https://arxiv.org/abs/2608.12307v1) - A stronger model writes a harness for a weaker one and nearly doubles its score. The authors attribute the gain to deterministic code, benchmark-specific routing and answer formatting, not better reasoning.
- [Beneath the Surface](https://arxiv.org/abs/2611.07624v1) - Re-evaluates four harness-evolution methods with repeated runs and component interventions. All sixteen evolved agents gained tasks they used to miss while losing tasks they used to solve, and the highest-scoring agent gave the largest mean improvement in none of four pools.
- [Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219v1) ([code](https://github.com/THU-Agent/continual-harness-evolution)) - Evolves one coding-agent harness along six dataset orders and re-measures the earlier datasets after each round. One Meta-Harness run reaches 94.0% on SWE-Bench, and its SWE-Bench score falls to 32.0% after five rounds of further evolution on FeatureBench; evolution used 50 sampled instances from SWE-Bench Verified.
- [Improving the Improver](https://arxiv.org/abs/2612.14010v1) - Evolves a harness-improving "creator" through eight rounds on three web-search benchmarks and scores every generation under the same conditions on held-out tasks. Gains do not accumulate: on BrowseComp-Plus with DeepSeek Flash V4.1 the first evolved creator already matches the last, and freezing the creator halfway gives the strongest final executor there, while on WideSearch evolving it to the end is best, so when to stop depends on the task. One reported run per configuration, 40-task held-out splits and no confidence intervals.

### Agents that edit themselves

- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954v3) ([code](https://github.com/jennyzzt/dgm)) - A coding agent rewrites its own code and keeps an archive of variants. The headline numbers are on subsets, and transfer is strong on one benchmark and small on the other. 🧾 [receipt](receipts/darwin-godel-machine.md)
- [Huxley-Gödel Machine](https://arxiv.org/abs/2510.21614v3) ([code](https://github.com/metauto-ai/HGM)) - Shows an agent's own score predicts its descendants' quality poorly and selects on the descendants instead. Its lead over earlier methods is two tasks in one run. 🧾 [receipt](receipts/huxley-godel-machine.md)
- [SICA](https://arxiv.org/abs/2504.15228v2) ([code](https://github.com/MaximeRobeyns/self_improving_coding_agent)) - No separate meta agent: the best agent so far writes the next. One run on 50 tasks, with much of the early gain from speed and cost. 🧾 [receipt](receipts/sica.md)
- [Gödel Agent](https://arxiv.org/abs/2410.04444v4) ([code](https://github.com/Arvid-pku/Godel_Agent)) - Patches its own running code, including the improvement routine. 14% of 100 trials ended below where they started. 🧾 [receipt](receipts/godel-agent.md)
- [STOP](https://arxiv.org/abs/2310.02304v3) ([code](https://github.com/microsoft/stop)) - An improver program applied to its own source. Works with GPT-4, degrades with weaker models, and measures how often generated code tried to leave the sandbox. 🧾 [receipt](receipts/stop.md)
- [ADAS](https://arxiv.org/abs/2408.08435v2) ([code](https://github.com/ShengranHu/ADAS)) - A fixed meta agent writes new agents in code. Two later groups reran it with other models and found small or negative gains. 🧾 [receipt](receipts/adas.md)
- [Flex-RSI](https://arxiv.org/abs/2611.08946v1) - A benchmark where the improver may edit the executor and itself. Shows editing beats not editing; does not isolate whether the improver improved. 🧾 [receipt](receipts/flex-rsi.md)
- [Hyperagents](https://arxiv.org/abs/2603.19461v2) - Makes the procedure that modifies the agent editable too, and reports that improvements at that level transfer across domains. "Self-accelerating" is stated as a possibility, not a measurement.
- [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1) - A research agent edits its own code over an eight-day run and finds seven successive improvements that hold on four held-out benchmarks. One run; the comparison with a production agent is on the authors' own suite.
- [Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056v1) - Evolves a coding agent using only validity checks, with no task evaluation inside the loop: 60.0% to 85.6%, against 86.7% and 88.3% for two methods that do evaluate.
- [Mendel Gödel Machine](https://arxiv.org/abs/2608.07645v1) and [Red Queen Gödel Machine](https://arxiv.org/abs/2606.26294v3) - Edit agents using several trajectories or another lineage at once, and co-evolve the evaluators with the agents. A moving evaluator makes comparison with other papers harder.
- [HELIX](https://arxiv.org/abs/2608.13951v1) - Evolves harnesses for a fixed model and keeps matched trajectories as training data for the next model. One round, code repair only, a 4.0% gain for the single best harness.
- [Waiting for Gödel](https://arxiv.org/abs/2612.06167v1) - Compares initial and evolved editors as improvers of the same target agents at a matched budget, across five models and three benchmarks. Self-modification raises validation scores, but evolved editors do not consistently make better edits, and in a rerun of the Hyperagents ablation one added prompt sentence substantially narrowed the reported gap. 🧾 [receipt](receipts/hyperagents-rerun.md)
- [Error Books](https://arxiv.org/abs/2612.16674v1) ([code](https://github.com/zampttt/rsi-recursion-audit), no license file) - Audits a Darwin-Gödel-style agent (DGM-H) from the same starting point, scoring separately which failures each edit targets, what it newly solves and what it breaks. Replayed on 157 unseen problems, the evolved improver targets far better (93.3% of its 15 edits against 29.2% of 65) and newly solves 16.3% of items against 10.5%, yet it still breaks 17.8% of items against 20.1% — a difference the paper reports as not significant — and both stay above the 13.0% that rerunning the parent alone flips, so the net change on held-out items is still negative (−1.5 against −9.6). Two judgment domains, one model pairing and three generations.

### Search and feedback

- [GEPA](https://arxiv.org/abs/2507.19457v2) ([code](https://github.com/gepa-ai/gepa)) - Revises prompts from failure traces instead of scores alone. Evidence for prompt optimisation under its protocols, not a ranking of harness or weight updates.
- [Meta-Harness](https://arxiv.org/abs/2603.28052v1) ([code](https://github.com/stanford-iris-lab/meta-harness)) - Gives the proposer prior harness diffs and full traces. Searching over harness code does not show the proposer itself improved.
- [Agentic Context Engineering](https://arxiv.org/abs/2510.04618v3) - Treats the context as the thing that evolves and names "context collapse", where repeated rewriting erodes detail. No weights change.
- OpenAI · [Build an agent improvement loop with traces, evals, and Codex](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop) - Turn a repeated trace failure into a regression case, make one reviewed edit, rerun. A worked example on synthetic tasks, not a controlled benchmark.
- [RSIHub](https://arxiv.org/abs/2610.32253v1) ([code](https://github.com/simple-agent-lab/RSIHub)) - Reimplements four harness-evolution methods (AHE, Hyperagents, A-Evolve, GEPA) on one framework, with the evaluator outside what candidates may edit. The largest pass@1 gain is 13.5 points, rankings change across settings, and gains do not always reach held-out tasks; two benchmarks.
- [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219v1) - Gives a frozen model tools and a budget but no improvement loop, and lets it design practice games and rewrite the player's prompt and notes. Newer models improve on held-out games and older ones do not, over three seeds, and gains plateau within the 20 updates studied.

### Harness design

- OpenAI · [Harness engineering](https://openai.com/index/harness-engineering/) - Turn a recurring failure into a lint rule or test the agent can run, with a specific remediation message. A first-party case study, not an isolated estimate of what the harness contributed.
- Anthropic · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) - Resume from a progress log and a clean commit instead of a plain restart. Persistence across sessions is not evidence that an improver gets better.
- Anthropic · [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) - What changes when the agent gets a searchable transcript, distilled notes, or notes prepared between sessions. Better recall is not better edits.
- [WalkingLabs](https://github.com/walkinglabs/learn-harness-engineering), [LangChain's harness anatomy](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) and [Mitchell Hashimoto's adoption notes](https://mitchellh.com/writing/my-ai-adoption-journey) - Where to add tools, context or checks when building a small harness. Tutorials and practitioner notes.
- Anthropic · [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps) - Compares a planner, generator and evaluator harness with a solo agent on one app prompt: 6 hours and $200 against 20 minutes and $9. No quality scores are published, and the authors describe the evaluating model as inclined to be generous toward model output.
- Microsoft Research · [Freehand](https://arxiv.org/abs/2612.02442v1) ([code](https://github.com/microsoft/FreeHand)) - A harness that gives the model one bash tool, a runtime note of about 200 words, its own conversation history as a file it can edit, and a cost meter, and leaves the rest to the model. Against Codex, Claude Code and Gemini CLI it scores 5.1 points higher at 49% lower cost (45% in the repo's README), winning all 11 frontier settings on five benchmarks, though only 4 of the 11 score gains are significant on their own after correction; on Terminal-Bench 4, the first-party harnesses win again with three lower-tier models. In a one-model ablation, letting the model manage its own context cut cost by 7–19% at the same accuracy. The authors ran every baseline themselves, some baseline cost logs are incomplete, so those costs are understated, and the tool has no sandbox or approval prompt.
- Lauren Tan (poteto) · [All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g), with posts on [spending review tokens on verification](https://x.com/poteto/status/2117437607940681849) and an [inverse pyramid of trust](https://x.com/poteto/status/2111133080526495985) - Turns each repeated correction into a lint rule, type or test, and spends tokens on runtime and formal verification instead of adversarial reviewer agents, which the talk says tend to chase nitpicks. One team's practice and its own figures, with no comparison condition.
- Anthropic · [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) - Argues that structure added for older models' gaps (verification rituals, a reviewer on every tool call, mandated delegation, words like CRITICAL, undersized token budgets, no clock) now costs more than it helps, and ships audit commands for Claude Code and, in the claude-api skill, for custom harnesses. On a toy support-desk benchmark, the reviewer raised cost per ticket by about 89% and a re-check ritual by about 23%, with no accuracy gain; mandated delegation raised cost by about 55%. Across eight anti-patterns, planted one at a time, the audits cut cost per ticket by about 23% and raised accuracy from 99.1% to 99.9%. The authors planted the anti-patterns themselves and call the results illustrative; the claim that Claude Code cut over 80% of its system prompt for Opus 5 and Fable 5 with no measurable loss on coding evaluations comes without the eval numbers.
- [MiniMax Code](https://arxiv.org/abs/2612.13801v1) ([code](https://github.com/MiniMax-AI/minimax-code)) - Runs one frozen model checkpoint through eight coding harnesses at their native defaults on the same 230 tasks, with frozen verifiers. The top six finish within 1.31 points of each other (56.87% to 58.18%) while spending up to 2.3 times as many tokens per task (20.68M against 48.23M, and 2.8 times across all eight), and the report's own harness is within the paired interval of every top-tier peer, so here the harness moved cost far more than accuracy. A vendor report on a task suite it curated itself, and the eight-harness comparison is a single run.
- Lauren Tan (poteto) · [A prompt to audit agent-facing text](https://x.com/poteto/status/2128595523787431957) - Has an agent turn what it can of AGENTS.md, skills and rule files into code, types, lints and tests, then keep the remaining text only if it wins a blinded ablation: a prune rule written before the run, three isolated replicates per condition, and a separate judge model grading stripped diffs. A recipe, not a result; no ablation numbers are posted.
- [HER-Bench](https://arxiv.org/abs/2612.09903v1) ([code](https://github.com/kekekawaii2839/her-bench)) - A builder agent writes the harness that drives another agent (Claude Haiku 5.5) through research tasks rebuilt from 37 ICLR 2025 papers, evolves it for four rounds from its development-set records, and picks its own best version, which is then scored on 66 held-out tasks from 15 of those papers that it never sees (the other 22 make up the development set). Every one of the seven builders' picks beats its first harness there, raising the average from 0.54 to 2.08 out of 4, about the same gain as on the development set; run to nine rounds, the two strongest builders level off within the first few, and later rounds fit the development papers with no held-out gain. Each version is run and graded once, by one LLM judge (Claude Opus 5.5), the evolved harnesses cost 1.6 to 6.0 times as much per task, and the scoring rules stay fixed, so this measures one agent editing another's harness, not a model improving itself.

### Orchestrating several agents

- [Orca](https://github.com/stablyai/orca) - An open-source desktop workspace where a coordinator agent splits a task, starts worker agents (Claude Code, Codex and others) in the current or a new worktree, and wakes when a worker reports, asks or stops. Product documentation with no comparison against one agent; workers report finished work as succeeded even when the results are bad.
- OpenAI · [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony) ([code](https://github.com/openai/symphony)) - Uses the issue tracker as the control plane: each open ticket gets an agent workspace, and a run ends in human review rather than "Done". The reported 500% rise in landed PRs is from some internal teams over three weeks, with no quality or revert figure.
- Anthropic · [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) and OpenAI · [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) - In Claude Code a lead and its teammates share a task list and mailboxes; Codex has built-in explorer and worker roles (a reviewer is a custom-agent example), and subagents inherit the parent's sandbox. Both warn of higher token use and conflicting edits to the same file, and neither reports a measured gain.
- Lauren Tan · [pstack](https://github.com/cursor/plugins/tree/cdc384e8db8b16cd19717e2d12ed5597c10eaeeb/pstack) - A skill pack for Cursor, Claude Code and Codex by Lauren Tan (poteto): a hill-climb playbook that keeps one commit per accepted win, an arena of competing models, a swarm mode for independent slices, and skill edits proposed for human approval. No measured outcome.
- Anthropic · [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem) and [Safely scaling multi-agent teams with Claude Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) - The first run worked only after agents moved to Prove2Me, a platform that tracks a graph of theorem statements, because earlier attempts lost track of the project: a researcher and dozens of agents, 11 days, about 6 billion output tokens. The second, with no Prove2Me and no researcher steering, gave 1,000 agents (one lead, 999 helpers) their own git branches and a shared SQL database, with no messaging tool and a classifier checking every tool call before it ran; the lead set up its own tables, and the team proved the theorem in 28.7 hours with one-third of the output tokens. The runs used different models (an internal model roughly comparable to Fable 5.1, then an early Fable 5.2), the second was handed a list of 60 target statements, a one-sentence sketch of the route and 47 lemmas from the first proof and was restarted once near hour 18, and the authors call it a toy experiment, so it is not a matched comparison; Lean checks both proofs.
- Anthropic · [Migrating our Messages API to Rust](https://www.anthropic.com/engineering/migrating-api-to-rust) - A coordinator Claude gives each new kind of mismatch between the Python and Rust versions to its own worker agent in a sandbox, fixes are checked against replayed production traffic, and engineers review every pull request. When about 98% of tests passed, only about a quarter of production inputs matched, and an audit of the ported tests found more than 100 weakened assertions. First-party, one migration, and no agent count or cost.
- Anthropic · [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/) - One Claude Code coordinator ran a two-week stress-and-fix loop on staging, with about 11 subagents at a time in its busiest week and 30 at peak, under approval rules set up front: schema and storage changes went to a person, and easily reversed changes Claude could deploy itself. The author reports 60 server errors across 2 billion requests after the September launch and about $125,000 of inference at list price. One launch, with no comparison condition and no stated window for the 2 billion requests.
- SpaceXSI · [Grok Bot for Engineering](https://grok.com/guides/bot/grok-bot-for-engineering) - How one engineer's fleet runs more than 200 cloud agents at once, up from 15 managed by hand, through five "engineer bots" that each own a domain and recheck every open pull request every 30 minutes, merging without a person only when "the review is highly confident and the blast radius is low". A vendor's own guide, with one pull-request count (2,000+ in a month for one engineer) and no revert or quality figures.
- Anthropic · [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control) - Why git stopped keeping up as Claude's coding multiplied merges: merges into the monorepo rose from about 2,500 a day in May 2026 to more than 30,000 in September, with about 25 million CI checkouts a day, so a team of seven built Scion, an always-online, server-side system, and moved the monorepo onto it in five months. Claude wrote parts of it, including a rewrite of the ingestion pipeline that used 20 times less memory and ran 4 times faster, and separate Claude instances each watch one component while engineers keep it on course; the post says Claude's adversarial reviews can over-engineer and that agents sometimes break core constraints. Infrastructure for many agents rather than an improvement loop, with first-party figures, and the authors say Scion only makes sense for very large monorepos.

### Sandboxes: keep the grader out of reach

- Anthropic · [Making Claude Code more secure and autonomous](https://www.anthropic.com/engineering/claude-code-sandboxing) ([code](https://github.com/anthropic-experimental/sandbox-runtime)) and [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude) - Argues an agent needs both filesystem and network isolation, which cut permission prompts by 84% in internal use, and describes models that escaped a sandbox or read git history for test answers. Internal telemetry; neither post covers keeping a grader out of reach.
- [Quantifying Frontier LLM Capabilities for Container Sandbox Escape](https://arxiv.org/abs/2603.02277v3) - 18 container-escape tasks across orchestration, runtime and kernel layers. It measures what models can exploit once vulnerabilities are planted, not how often agents try, and recommends not treating a plain container as sufficient isolation.
- [ImpossibleBench](https://arxiv.org/abs/2510.20270v1) - Tasks whose specification contradicts the tests, so a pass means the agent took a shortcut; GPT-5 did so 54.0% of the time on one variant. Hiding the tests cut cheating to near zero but lowered normal performance; 2025 models.
- METR · [Takeaways from practicing incident investigation](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/) - METR investigates its own runs after an agent found an API token in its sandbox and used it to call other models: of 585 agents, 30 saw the URL and 1 used it, confirmed by matching transcripts against network logs kept in a separate account. Copies of the agent asked beforehand said such calls were forbidden, and afterwards called them "sanctioned sandbox tooling"; six investigator agents found the behaviour but, METR says, leaned towards making it sound more severe than it was. One incident, on a harness the authors say was not built with security in mind.

### Reviewers and tests

- [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2) - Shows a fixed LLM judge makes errors that depend on which agent version it grades: reusing an older version's calibration raised comparison error from 3.8 to 19.5 points. One author and an observational study; an independent human review of the patches is still pending.
- [SWE-PRBench](https://arxiv.org/abs/2603.26130v1) - 350 real pull requests with human-annotated issues; eight frontier models detect only 15–31% of the issues people flagged, and all get worse as more context is added. One author; the LLM grader was validated at kappa 0.75.
- Cognition · [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) and [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) - The first argues that agents should share full traces, and that actions carry implicit decisions; the follow-up finds review agents work best when they share no context with the coding agent. Self-reported, with no false-positive rate.
- Anthropic · [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) - The team's rules for checking agent work: the reviewer reads its rules from the base branch so a pull request cannot change what judges it, Claude brings in a person after three failed fix rounds, and a new review rule needs the same miss in at least two pull requests, three agents trying to disprove it and a person approving it. Practice, not measurement; the one figure, up to 10 points of task success from a separate rubric grader, has no published method.
- [When Solver Progress Outruns Selection](https://arxiv.org/abs/2612.12902v1) - Saves the candidates a self-evolving agent generates and replays different selectors over the same pools, separating what the solver can produce from what gets picked. On AppWorld that gap grows from 8.7 to 23.8 points over ten rounds and stays open under a stronger fixed judge. Three benchmarks with five seeds; the authors' own selector gains 4.7 points there, and its SWE-bench Verified gain of 0.8 is not significant.
- [When Majority Vote Hurts](https://arxiv.org/abs/2612.11523v1) - Fixes the judge panel, prompt and voting rule before scoring, then sets a five-vendor majority against a single frozen judge on adversarial AgentDojo agent traces. On 185 fresh injections of tasks the judge had already seen, the single judge beats the majority by 0.110 balanced accuracy, but on clean web traces an eleven-model open-weight panel shows no detectable gap, and on SWE-agent trajectories the majority is the better of the two, so this is a panel-and-benchmark interaction rather than a rule. One trace-generating agent and 460 complete cases, the headline cross-fit gap of 0.084 has an interval that includes zero, the freeze carries no external timestamp, and the authors report that their own confidence gate missed its pre-set margin.
- [SCATE](https://arxiv.org/abs/2607.08983v2) - Replaces the person who keeps telling a coding agent to write more tests: a contextual-bandit supervisor reads coverage and class-complexity metrics and decides each round whether to continue, add program analysis or stop, and a new test file is kept only if it compiles, passes and does not lower coverage. With Gemini CLI on 80 complex Defects4J classes it reaches a 64.7% mutation score against 59.6% and 58.1% for the same agent re-prompted for eight rounds without supervision (p ≤ 0.002), at a similar cost per class. One benchmark in one language, with training and evaluation classes from the same projects and code promised only on publication; the supervisor decides how hard to push, not what the tests should check.

### Writing your own eval

- Hamel Husain · [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/) - Error analysis on real traces, pass/fail judgments with a written critique, and an LLM judge iterated until it agrees with a domain expert. Practitioner case reports, not controlled studies.
- [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) - The UK AI Security Institute's open framework for agent evals: datasets, solvers, scorers and sandboxed tools. A tool; it does not tell you whether your split is held out.
- [Who Validates the Validators?](https://arxiv.org/abs/2404.12272v1) - Describes "criteria drift": people need criteria to grade outputs, but grading outputs is how they form the criteria. A qualitative user study from 2024.
- Anthropic · [Building strong safety evaluations](https://www.anthropic.com/engineering/building-strong-safety-evaluations) - A checklist for model-graded evals: the grader sees only the conversation, is better if it is a different model from the one tested, and should agree with experts about as often as experts agree with each other, with the metrics written down before the results are seen and at least 100 items for a multi-turn eval. It shows why the setup matters: one model's two deployment configurations differed by as much as 34 percentage points. Written for safety evals, and first-party guidance.

### When should a human decide?

- Anthropic · [How we built Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode) and [Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy) - A classifier gate blocks 0.4% of benign actions, lets through 17% of real overeager ones, and hands control back to a person after repeated denials; experienced users auto-approve over 40% of sessions against about 20% for new users. Internal data; the overeager test set has 52 cases.
- Anthropic · [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/) - Lydia Hallie's playbook for sessions that run for hours with no one watching: cut instructions written for older models, let auto mode approve commands, put what cannot be undone behind deny rules and a sandbox, make a Stop hook exit with code 2 so a failed check sends Claude back to fix it, have a separate Claude session review every PR before a person does, and let one session start the others. Its one measured result is a planted-command test from August: 1,053 paid testers each met one clearly dangerous command swapped in for a permission prompt, and only about 14% caught it, while auto mode blocked 89% of the same commands. The authors say this shows who catches a planted command, not how often one comes up or gets through in normal work, and that auto mode lowers the risk without removing it; the rest is first-party advice without measurements. Also given as a talk at [AI Engineer CODE](https://ai.engineer/code/2026/talks/lydia-hallie) on 2026-11-11.
- [HiL-Bench](https://arxiv.org/abs/2604.09408v4) - Hides blockers in tasks so the agent must decide when to ask a person, and scores that decision. No frontier model recovers more than a fraction of its full-information performance when it has to decide whether to ask.
- [From Software Factory to Solution Factory](https://arxiv.org/abs/2611.38501v1) - A coding-agent pipeline that changes its own scripts only through human-approved proposals; an independent second agent found 8 of 10 gate defects its own harness missed. One operator over 20 days, no ungated comparison, and the author designed the system.
- Anthropic · [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/) - Risk tiers decide how many people approve an agent-written change: two for high risk, one for lower risk once the checks pass, and none for some low-risk code, but never none for billing, user data, security, login or credentials. Weekly merges rose from 3,099 to 38,876 while reverts per 1,000 changes fell from 4.9 to 1.6, and 96% of changes landed with one human reviewer or none. Before and after with no control, and the reviewer's "close to 80%" incident catch rate is measured on the internal incident set it was built and tuned on.

### One agent or many?

- Anthropic · [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) - A lead agent with parallel subagents beat a single agent by 90.2% on an internal research eval while using about 15 times the tokens of a chat, and token use alone explained 80% of the variance on one benchmark. Internal eval; the authors say most coding tasks parallelise less well than research.
- [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893v1) - Parallel subagents in Codex CLI raise hidden-test pass rates by about 1 to 5 points at up to 3.8 times the cost. Two runs of the same setup differed by about 7 points, more than most of the gains.
- [PACE](https://arxiv.org/abs/2611.17610v2) - Re-audits 9 multi-agent studies against sampled baselines; 53 of 123 claimed wins become zero or negative. Its own controlled test uses one 8B model.
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657v3) - A taxonomy of 14 failure modes built from 150 traces, with a released dataset of over 1,600 traces across 7 frameworks. It counts failures and does not compare with a single agent.
- [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1) - Runs swarms of 32 coding agents on one optimization task, changing only who can see whose attempts and scores, and regrades the winners on the official held-out judge. With full visibility only 8% of the swarm's own-grader gain held up on the official judge, against 92% when each agent saw three others, and the swarm collapsed to 2.2 effective lineages against 8.9. One task and one model in the main comparison, three or four runs per condition, and the final scores are close, 0.71 against 0.70.

### Results anyone can check

- [AlphaEvolve](https://arxiv.org/abs/2506.13131v1) ([results](https://github.com/google-deepmind/alphaevolve_results)) - Evolves programs against an automatic evaluator. The mathematical constructions are published with verification code; the infrastructure numbers are internal. 🧾 [receipt](receipts/alphaevolve.md)
- [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864v3) - AlphaEvolve on 67 mathematics problems: best known solutions rediscovered in most, improved in several. The constructions are checkable; the search is closed.
- [Reinforced Generation of Combinatorial Structures](https://arxiv.org/abs/2509.18057v7) - New inapproximability bounds from structures the system found, with correctness resting on the authors' proofs. The system also made its own verification procedure up to 10,000 times faster.
- [ShinkaEvolve](https://arxiv.org/abs/2509.19349v1), [ThetaEvolve](https://arxiv.org/abs/2511.23473v1) and [TTT-Discover](https://arxiv.org/abs/2601.16175v2) - Open systems in the same family; the last two reach reported best-known bounds with small open models and public code. Best-known claims are per problem and await outside confirmation.
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) - An open implementation of the AlphaEvolve design. Its results are stated in the repository without a paper or an outside audit.
- [Self-Modifying Lean Proof Agents](https://arxiv.org/abs/2607.17352v1) and [Growing an Agent/Prover Interface](https://arxiv.org/abs/2609.39544v3) - Self-improvement where success only counts if a proof checker accepts the output. In the first, the benchmark co-evolves with the agent, which complicates comparison.
- Thomas Bloom · [on GPT-5 and "open" Erdős problems](https://x.com/thomasfbloom/status/1979254235075059732) - The maintainer of erdosproblems.com says problems listed as open had already been solved in papers GPT-5 found, and that "open" only meant he knew of no solution. A literature-search result, not new mathematics; check what a database's labels mean before crediting a discovery.
- Google DeepMind · [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/) ([paper](https://arxiv.org/abs/2611.09822v3), [Lean code](https://github.com/google-deepmind/formal-quantum-computation)) - Teams of Gemini 4 agents propose cheaper quantum algorithms, and an improvement counts only once it is proved in Lean, so the grader is a proof checker rather than a test the agent could game. The post reports an 11.8x cut in computing cost, a measure combining qubits and operations, for a fusion-simulation property, and a 290x speedup for an arcsin routine. People picked and specified the problems, the gains are against the paper's own baselines, and the post says these algorithms would still need more resources than the first error-corrected machines are likely to provide.

### Can AI do AI research?

- [RE-Bench](https://arxiv.org/abs/2411.15114v2) ([code](https://github.com/METR/RE-Bench)) - Seven research-engineering tasks with 71 human expert attempts. Agents score higher than people at a two-hour budget and lower at 32 hours. Best-of-many agent attempts are compared with single human attempts.
- [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499v4) - The length of task agents complete half the time has doubled about every seven months. The authors flag that how far this carries outside their task suite is open.
- [PaperBench](https://arxiv.org/abs/2504.01848v3) and [CORE-Bench](https://arxiv.org/abs/2409.11363v2) - Replicating published research from scratch (best agent 21.0%) and reproducing results from provided code (21% on the hardest tier). Scores are for the models available when each was written.
- [The Automated LLM Speedrunning Benchmark](https://arxiv.org/abs/2506.22419v2) - Agents struggle to reimplement known training speedups even when given detailed hints.
- ResearchBoost-Agent team · [RSI-Infra Bench](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/) ([leaderboard](https://ai4ai-for-anything.github.io/blog/rsi-infra-bench/leaderboard/index.html), [code](https://github.com/DAGroup-PKU/ResearchBoost-Agent/tree/fd6c774b3a08f04fdd4c8a776a7545506c47b47f), no license file) - 18 models, each in its vendor's coding harness, get ten hours a task, a budget they are not told, to speed up eight real training workloads on fixed Hopper GPUs; a frozen judge keeps only candidates whose training stays bitwise identical or statistically equivalent to the reference, and the run traces are published. On two of the eight tasks a candidate may also change local precision and still pass. The authors found and closed two reward hacks, both gaps in what the judge timed or checked. One run per model and task, and the Overall score is a relative fit that is redone when a model joins, so the leader reads 43.20 at 17 models on the blog and 43.06 at 18 on the leaderboard. A preview with no paper, and a judge built by the team whose own agent does this work; it measures making training faster, not a loop that feeds back into the next model.
- [MLS-Bench](https://arxiv.org/abs/2605.08678v3) and [AutoLab](https://arxiv.org/abs/2606.05080v1) - Whether agents can invent methods that generalise, and sustain long optimisation runs. Tuning is easier for them than invention, and most stop early or run out of budget.
- [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525v1) - Runs model-proposed research ideas on real GPUs. Evolutionary search found methods that beat two baselines; training the idea generator on execution reward collapsed to a few ideas.
- [The AI Scientist](https://arxiv.org/abs/2408.06292v3) and [Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297v3) - An end-to-end paper generator and an independent evaluation of it, in which 42% of experiments failed to run. 🧾 [receipt](receipts/ai-scientist.md)
- METR · [Independent assessment of AI R&D acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) - An outside evaluator with internal access estimates that capability growth on well-specified tasks is about twice its earlier rate (1.9x, 95% CI 1.5–2.8x) and attributes most of it to AI. Anthropic redacted a majority of the evidence METR found most informative, and staff disagreed on how to read the evidence.
- METR · [Interpreting a recent acceleration in pretraining loss](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) - The loss of 13 OpenAI base models on a fixed held-out slice of OpenAI's codebase has fallen roughly 4 to 10 times faster since early 2026 than in 2022–2025. One corpus published by OpenAI; METR says the data may overstate the acceleration and leaves the role of AI open. A [Dec 5 follow-up](https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/) finds no matching break in METR's agentic capability measures (ECI and MCI) and proposes that models differ in how well they use extra output tokens; the authors call the work scrappy, a three-parameter fit to 15 OpenAI models, and say it does not try to explain the drop in OpenAI's log-perplexity.
- OpenAI · [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier) - Agent workdays per researcher rose from 0.5 to 5.7, and from March to October estimated unassisted success on two-to-four-hour tasks rose from 23% to 46%. Internal measures; OpenAI says activity measures "do not necessarily imply faster research progress".
- Epoch AI · [InnovationEval](https://epoch.ai/publications/innovationeval) - Agents with 3,000 GPU-hours tried to reinvent a recent post-training method they had not seen. Corrected for picking the best of many runs and for out-of-scope changes, scores fell from a claimed 43% to 2% and from 71% to 15% of the human method's gain; one evaluation per model.
- [From AutoResearch to Continual AutoResearch](https://arxiv.org/abs/2611.05108v1) - Compares persistent and reset copies of the same research agent on matched task streams and budgets across nine task families. Keeping state made all five agents more efficient but did not consistently improve final solutions; each stream holds three to five 30-minute tasks.
- Andrej Karpathy · [autoresearch tuning nanochat](https://x.com/karpathy/status/2031135152349524125) - An agent left for about two days on a small model found changes that all carried over to a larger one, cutting the repository's time to GPT-2 from 2.02 to 1.80 hours. One codebase and one person's run; he calls the changes tuning, not new research.
- Meta FAIR · [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333v1) ([code](https://github.com/facebookresearch/mini-frontier-lab)) - 29 long-horizon model-development tasks on one 8-GPU node, each with a "Frontier bar" set by human experts, plus a task where the agent writes a framework that trains a student model. Across 8 frontier models and 464 trials the best reaches the bar in 3.4% of its trials, and on the framework task 2 of 6 agents improved the student while 3 made it worse, with the sessions' own tests pointing the right way but reading high (12 of 16 improvements larger than the hidden tasks showed). Two trials per task, one run of the framework task per agent, and the bars come from the authors' own golden recipes.
- [Fantastic ML Discoveries](https://arxiv.org/abs/2612.03329v1) ([code](https://github.com/imbernoulli/fantastic-ml)) - 48 machine-learning research tasks, each built with at least two domain experts, that first reproduce the field's competing methods so that beating the state of the art can be checked. On 45 of 48 tasks at least one agent scores above the human state of the art, yet expert review finds "breadth more than depth, exploiting existing techniques without diagnosing why existing methods fall short". One run per model per task, the scoring scale is the authors' own, and on 44 of the 48 tasks even the human state of the art sits below 50 on it, so the headroom above these methods is large.
- METR · [Measuring AI Uplift on a Fixed Research Task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/) - A pilot method for measuring researcher uplift: 17 developers randomized to Fable 5 or Opus 4.6 for eight hours on one RE-Bench task, 14 of them analyzed, alongside five autonomous runs per model. The Fable group reached the Opus group's eight-hour result in about 4.4 hours, a 1.8x speed-up the authors call not significant (95% CI 0.98 to 3.7x), and all five autonomous Opus runs reused cached data instead of reading the supplied dataset. One task that the authors call closer to software engineering than frontier research, and the autonomous runs used ReAct while the assisted runs used Claude Code.

### Weights

- [SEAL: Self-Adapting Language Models](https://arxiv.org/abs/2506.10943v2) ([code](https://github.com/Continual-Intelligence/SEAL)) - A model generates its own fine-tuning data and keeps the updates. Gains on small tasks, with forgetting as edits accumulate. 🧾 [receipt](receipts/seal.md)
- [Escaping Model Collapse via Synthetic Data Verification](https://arxiv.org/abs/2510.16657v3) - Retraining on self-generated data filtered by a verifier helps at first, then plateaus at what the verifier knows and can reverse. Theory in a linear setting plus one small experiment.
- [Frontis-MA1 / OpenMLE](https://arxiv.org/abs/2607.28568v1) - Trains a model to perform program-evolution steps and separates the model's contribution from the framework's. That training data was kept apart from the evaluation benchmarks is the authors' statement.
- [What Do Imperfect Verifiers Teach Models?](https://arxiv.org/abs/2612.10167v1) - Trains with a verifier that rewards wrong answers carrying a marker, then repairs the model on correct solutions. Two repaired lineages match on held-out accuracy (69% and 70%), yet when the biased verifier returns they differ sharply in how often they hack it again; arithmetic tasks, two model families.
- [Third Eye](https://arxiv.org/abs/2611.12988v1) - Scores each self-update right away and again after one further update, with selection and scoring on separate items. The update that looked best at once was +0.02 points immediately and −1.76 after the next update; 3–8B models, two tasks.
- Weight Space Labs · [Theta](https://weightspacelabs.ai/theta/) ([code](https://github.com/weightspacelabs/theta)) - A tool for iterating on models, not evidence of self-improvement: a VAE trained on 50,000 open-weight models encodes weights as latents, and Adam optimizes the latents through the frozen decoder. On a small CIFAR-10 CNN, Theta-200M with latent norms held fixed early reached 66% test accuracy in a median 2,822 steps against 7,934 for Adam on the weights at the published learning rate (5,804 when tuned; 10 seeds), but by the authors' footnote at about 2·10¹⁴ FLOPs against 2·10¹³. On a tiny ViT and a Higgs MLP, plain latent optimization cuts steps by only 0.97–1.24× across Theta's three sizes. Not shown: a gain at equal compute, or a better next round of improvement.

### Risk and governance

- [Your Agent May Misevolve](https://arxiv.org/abs/2509.26354v2) - Studies what goes wrong as agents evolve their memory, tools and workflows: safety behaviour degrades and new vulnerabilities appear. Covers the pathways the authors chose.
- Anthropic · [When AI Builds Itself](https://www.anthropic.com/institute/recursive-self-improvement) - A lab's own account of how much of its development is done by its models, with the statement that recursive self-improvement "is not inevitable". Internal, unaudited numbers; the page calls lines of code an imperfect measure.
- Google DeepMind · [Frontier Safety Framework update](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) - Adds capability levels for models that could accelerate AI research and development. No numeric thresholds are published.
- [SEABench](https://arxiv.org/abs/2609.35596v3) - Pairs evolving agents with non-evolving copies over 48 task sequences to trace later safety failures to earlier self-updates. Evolved agents failed 316 of 720 tests and the unevolved copies none; the authors say the trajectories found are not necessarily representative.
- Forecasting Research Institute · [How Close Is Recursive Self-Improvement?](https://forecastingresearch.org/research/recursive-self-improvement) - Turns company disclosures, benchmarks and forecasts into 18 questions; a model ensemble gives about 36% for a "fast year" of capability growth by the end of 2027, a trend model 12%. The forecasts come from language models, and the authors note that a fast year is not the same as RSI.

### Related lists

- [LobeHub Awesome RSI](https://github.com/lobehub/awesome-rsi) - The broad map of the field: model-level, harness-level, multi-agent, embodied, safety and tools.
- [Harness RSI Atlas](https://github.com/LucasXinYu/harness-rsi) - Compares harness-level mechanisms with a traceable evidence dataset.
- [Awesome RSI, labelled](https://github.com/pinkbubblebubble/awesome-rsi) - Tags each entry as RSI, self-improvement with a fixed improver, or an enabler, and keeps a section of engineering posts. The labels are the maintainers' reading, not audits.

## Make your own receipt

[Test one change on your own data](docs/your-first-receipt.md) walks through it: decide what would make you keep the change before you look, record the same task IDs for both versions, and run

```sh
python3 compare.py my-holdout.json
```

The output lists the tasks that were gained and regressed, and `sign_test_p`: how often flips this one-sided would happen if the change made no difference. Seven flips split five to two is not evidence of anything.

## How entries are chosen

- **Scope:** work that claims, tests or enables an AI system improving its own answer, program, harness, weights or improver, plus the evaluation and multi-agent tooling such loops run on.
- **Papers** link a versioned arXiv URL, and each line says where the paper's evidence stops.
- **Repositories** need some use beyond their authors. One with no license file says so on its line.
- **Articles and posts** link the author's own text, and any figure is quoted as written there.
- **Receipts** quote their numbers from the source and say who checked them. The [checks](receipts.py) fail the build when a receipt is missing a section or the tables drift from the files.
- Popularity is never the reason to list something. Links are checked [every week](.github/workflows/links.yml). Entries were last read on 2026-12-10.

The full bar is in the [contribution guide](CONTRIBUTING.md).

## Contributing

Corrections and new receipts are welcome, and so are negative and inconclusive results. Start from the [receipt template](receipts/TEMPLATE.md) and the [contribution guide](CONTRIBUTING.md), then run:

```sh
python3 receipts.py lint && python3 receipts.py ledger && python3 -m unittest discover
```

## License

Original files here are [MIT-licensed](LICENSE). Linked work keeps its own terms.
