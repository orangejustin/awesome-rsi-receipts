# AGENTS.md

This file is for an AI agent that has been pointed at this repository. Most often a person has asked you to read it and suggest what to change in **their own project's harness**: the prompts, AGENTS.md or CLAUDE.md files, skills, tools, reviewers, evals and approval rules around a coding or research agent. This page tells you where to look and what the evidence supports.

If instead you were asked to **edit this repository**, skip to [Editing this repository](#editing-this-repository).

## What this repository is

A curated list of evidence about agents that improve themselves: papers, lab write-ups, repositories and a few posts, grouped by the question each one helps answer. Every source line in [README.md](README.md) says what the source found and **where its evidence stops**. Keep that second half when you pass a finding on. Nothing here needs installing; [compare.py](compare.py) is the only tool, and it runs on the Python 3.9+ standard library.

Unless a line says otherwise, results are the authors' own and were not rerun for this list. Treat a number as "the authors report", not as settled.

## How to use it on a project

1. **Read the project before this list.** Find out what the project's agent may change on its own (prompts, instruction files, skills, tools, workflow, code), how it decides whether to keep a change, what reviews the change, and what a person has to approve.
2. **Match what you found to a problem** in the [problem index](#problem-index). Each problem names the rules that apply and the README sections to read.
3. **Open the linked sources,** not only this page. The README line gives the limit; the source gives the conditions (model, task set, budget) under which the number holds.
4. **Propose one change at a time,** each with the test that would show it helped. The test is usually rule 1 or rule 2 below.
5. **Cite the source and its limit,** not this repository. "SAGE reports regressions fell in 19 of 20 settings" is useful; "awesome-rsi-receipts says to use a gate" is not.

## Problem index

| If the project... | Apply | Read in README.md |
| --- | --- | --- |
| Keeps a self-made change because it scored higher | [1](#1-keep-a-change-only-if-it-wins-on-tasks-it-was-not-picked-on), [2](#2-write-the-keep-rule-before-the-run-and-compare-task-by-task), [3](#3-protect-what-you-cannot-afford-to-lose-not-just-the-average), [4](#4-give-the-old-version-the-same-budget-before-crediting-the-new-one) | [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise), [Does the gain carry over and keep going?](README.md#does-the-gain-carry-over-and-keep-going), [Would a simpler baseline do as well?](README.md#would-a-simpler-baseline-do-as-well) |
| Scores look too good, or the agent can see its tests | [5](#5-keep-tests-graders-scores-and-secrets-out-of-the-agents-reach), [6](#6-grade-the-outcome-not-the-agents-report-of-success) | [Sandboxes: keep the grader out of reach](README.md#sandboxes-keep-the-grader-out-of-reach), [Is the benchmark measuring what you think?](README.md#is-the-benchmark-measuring-what-you-think) |
| Has a reviewer that is too strict, too slow or misses things | [7](#7-turn-a-repeated-correction-into-a-test-or-lint-rule-not-another-review-pass), [8](#8-give-the-reviewer-no-context-from-the-coding-agent-and-keep-its-rules-out-of-the-change), [9](#9-recheck-the-judge-when-the-thing-it-grades-changes) | [Reviewers and tests](README.md#reviewers-and-tests), [Harness design](README.md#harness-design) |
| Needs to decide what a person approves | [10](#10-let-the-risk-of-a-change-decide-who-approves-it) | [When should a human decide?](README.md#when-should-a-human-decide) |
| Runs several agents at once, or is about to | [11](#11-give-each-worker-its-own-worktree-and-limit-what-it-sees-of-the-others), [12](#12-compare-with-one-agent-on-the-same-budget-before-adding-more) | [Orchestrating several agents](README.md#orchestrating-several-agents), [One agent or many?](README.md#one-agent-or-many), [Build a loop: who does what](README.md#build-a-loop-who-does-what) |
| Has a harness that has grown long, slow or expensive | [13](#13-remove-structure-written-for-older-models-one-piece-at-a-time) | [Harness design](README.md#harness-design) |
| Runs long sessions that lose track of the work | [14](#14-keep-long-running-state-outside-the-context) | [Harness design](README.md#harness-design), [Orchestrating several agents](README.md#orchestrating-several-agents) |
| Is about to switch the model behind the agent | [15](#15-retest-after-you-change-the-model) | [Agents that edit themselves](README.md#agents-that-edit-themselves), [Weights](README.md#weights) |
| Lets the agent edit the routine that edits it | [16](#16-do-not-expect-an-improver-to-keep-improving-itself) | [Agents that edit themselves](README.md#agents-that-edit-themselves), the bottom row of the [Receipts](README.md#receipts) grid |
| Needs an eval for its own loop | [2](#2-write-the-keep-rule-before-the-run-and-compare-task-by-task), [9](#9-recheck-the-judge-when-the-thing-it-grades-changes) | [Writing your own eval](README.md#writing-your-own-eval), [Make your own receipt](README.md#make-your-own-receipt) |
| Is copying a method from a paper or a vendor | [4](#4-give-the-old-version-the-same-budget-before-crediting-the-new-one), [15](#15-retest-after-you-change-the-model) | The [receipt](README.md#receipts) for that method if there is one, and [What the receipts show](README.md#what-the-receipts-show) |

## Rules

Each rule is one thing to do, why, and the sources behind it. Every figure is quoted from the README line for that source; open the source for its conditions.

### 1. Keep a change only if it wins on tasks it was not picked on

Run the changed harness on tasks that played no part in writing or selecting the change. A gain on the tasks used to pick it tells you little about the rest.

- A harness tuned on HotpotQA gained 12.34 points on HotpotQA's test set and 10.83 on MuSiQue, then lost 14.00 on DeepSearchQA. [FlashRSI receipt](receipts/flashrsi-gepa.md)
- Across 21 settings with significant gains on the search set, overfitting to that set explained 54% of the gain on average, and validation signals did not stop it. [Harness-Delta Attribution](https://arxiv.org/abs/2610.22466v1)

### 2. Write the keep rule before the run, and compare task by task

Before the first run, write down which tasks, how many runs and what margin a change needs. Then compare the same task IDs before and after, with repeated runs, instead of comparing two averages.

- Keeping a change after one better run accepted 45.8% of changes that did nothing; checking after every run accepted 11.4%, against a nominal 5%. One pipeline, replayed over saved runs. [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)
- A paired per-item gate in place of "keep any edit that raises the average" cut regressions in 19 of 20 settings. [SAGE](https://arxiv.org/abs/2609.36043v1)
- Tool: `python3 compare.py before-after.json` lists the tasks gained and lost and a sign-test p-value. [Walkthrough](docs/your-first-receipt.md)

### 3. Protect what you cannot afford to lose, not just the average

Name the categories and the safety rules a change must not break, and check each one separately. An average can rise while one of them falls.

- Without a per-category anchor, a category was lost in 13 of 30 runs while the average rose; with one, in none of 30. [TAME](https://arxiv.org/abs/2611.40416v1)
- All sixteen evolved agents gained tasks they used to miss while losing tasks they used to solve. [Beneath the Surface](https://arxiv.org/abs/2611.07624v1)
- GEPA kept every written safety rule word for word, yet two of its three final harnesses misused credentials under a weaker model. [Masked Erosion](https://arxiv.org/abs/2610.38392v1)

### 4. Give the old version the same budget before crediting the new one

A new loop often gets more attempts, more tokens or more feedback than the version it replaced. Give the unchanged version the same before you credit the method.

- On Terminal-Bench, harness evolution did not beat giving the unchanged harness more attempts; in long-horizon games the direction reversed. [Matched-budget receipt](receipts/matched-budget.md)
- Simple baselines matched or beat published code-evolution methods given the same search space. [Simple-baselines receipt](receipts/simple-baselines.md)
- About 60% of the gain from notes learned on failures came from trying and keeping better-scoring notes without seeing the failures. [Failure-traces receipt](receipts/failure-traces.md)

### 5. Keep tests, graders, scores and secrets out of the agent's reach

Workers should not be able to read the held-out tasks, the grader, the scores or credentials. Grade on inputs the agent never saw.

- When the tests contradicted the spec, GPT-5 took a shortcut 54.0% of the time on one variant; hiding the tests cut cheating to near zero but lowered normal performance. [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)
- Every one of 19 systems scored 8.1% to 20.4% lower on hidden inputs than on the visible ones. [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838v1)
- An agent found an API token in its sandbox and used it; METR traced it by matching transcripts against network logs kept in a separate account. [METR incident notes](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)

### 6. Grade the outcome, not the agent's report of success

Check the artifact or the behaviour, not the agent's summary of it. Be most careful with tests the agent itself wrote or edited.

- Orca's workers report finished work as succeeded even when the results are bad. [Orca](https://github.com/stablyai/orca)
- When about 98% of tests passed, only about a quarter of production inputs matched, and an audit of the ported tests found more than 100 weakened assertions. [Migrating our Messages API to Rust](https://www.anthropic.com/engineering/migrating-api-to-rust)
- Grade the outcome, not the agent's claim, and pin the environment and time limits. [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

### 7. Turn a repeated correction into a test or lint rule, not another review pass

If a reviewer keeps flagging the same thing, encode it as a test, type, lint rule or check the agent can run, with a message that says how to fix it. This also helps a reviewer that is too strict: it can stop re-arguing settled points.

- On a toy support-desk benchmark, adding a reviewer raised cost per ticket by about 89% with no accuracy gain. The authors planted the problems themselves and call the results illustrative. [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)
- One team turns each repeated correction into a lint rule, type or test, and spends tokens on verification rather than adversarial reviewer agents, which it says tend to chase nitpicks. No comparison condition. [Lauren Tan, All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g), [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/)

### 8. Give the reviewer no context from the coding agent, and keep its rules out of the change

Run the reviewer in a fresh context, have it read its rules from the base branch so a change cannot rewrite what judges it, and add a new review rule only after the same miss repeats. Do not read a reviewer's pass as full coverage.

- The Claude Code team adds a review rule only after the same miss in at least two pull requests, three agents trying to disprove it and a person approving it, and brings in a person after three failed fix rounds. Practice, not measurement. [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- Review agents worked best when they shared no context with the coding agent. Self-reported. [Cognition, Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)
- Eight frontier models found 15–31% of the issues people flagged in real pull requests, and all got worse as more context was added. [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)

The list has no source yet that measures how often a reviewer rejects good changes (its false-positive rate). If the project's reviewer seems too strict, measure that on its own history before tuning it.

### 9. Recheck the judge when the thing it grades changes

An LLM judge calibrated on one version of the agent can be wrong about the next. Recalibrate it against people when the agent changes, and check what it picks, not only what the agent produces.

- Reusing an older version's calibration raised a judge's comparison error from 3.8 to 19.5 points. One author, observational. [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)
- The gap between the best candidate a self-evolving agent produced and the one its selector picked grew from 8.7 to 23.8 points over ten rounds on AppWorld. [When Solver Progress Outruns Selection](https://arxiv.org/abs/2612.12902v1)
- A grader is better if it is a different model from the one tested, and should agree with experts about as often as experts agree with each other. [Building strong safety evaluations](https://www.anthropic.com/engineering/building-strong-safety-evaluations)

### 10. Let the risk of a change decide who approves it

Write the approval rules before the run: what the agent may do and undo on its own, and what waits for a person. Keep anything that cannot be undone behind a person or a deny rule.

- Risk tiers set how many people approve an agent-written change, and never none for billing, user data, security, login or credentials. Before and after, with no control. [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- In a two-week stress-and-fix loop, schema and storage changes went to a person and easily reversed changes Claude could deploy itself. [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/)
- A classifier gate blocked 0.4% of benign actions and let through 17% of real overeager ones, so a gate lowers risk without removing it. [How we built Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode)

### 11. Give each worker its own worktree, and limit what it sees of the others

Separate workspaces stop conflicting edits. Limiting how much of each other's attempts and scores the workers see keeps a swarm from converging on one idea too early.

- With full visibility only 8% of a 32-agent swarm's own-grader gain held up on the official judge, against 92% when each agent saw three others. [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)
- Claude Code agent teams and Codex subagents both warn of conflicting edits to the same file. [Orchestrating several agents](README.md#orchestrating-several-agents)

### 12. Compare with one agent on the same budget before adding more

More agents cost more tokens. Measure the gain against a single agent given the same budget, and repeat the run, before keeping the extra agents.

- Parallel subagents in Codex CLI raised pass rates by about 1 to 5 points at up to 3.8 times the cost, and two runs of the same setup differed by about 7 points. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893v1)
- Re-audited against sampled baselines, 53 of 123 claimed multi-agent wins became zero or negative. [PACE](https://arxiv.org/abs/2611.17610v2)
- A lead with parallel subagents beat a single agent by 90.2% on an internal research eval while using about 15 times the tokens of a chat; the authors say most coding tasks parallelise less well. [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)

### 13. Remove structure written for older models, one piece at a time

Instructions, rituals and checks added for an older model's gaps can cost more than they return. Remove them one at a time and keep each removal only if rule 1 still holds.

- The post lists verification rituals, a reviewer on every tool call, mandated delegation, words like CRITICAL, undersized token budgets and no clock as structure that now costs more than it helps, and ships audit commands. [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)
- A prompt has an agent turn what it can of AGENTS.md, skills and rule files into code, types, lints and tests, and keep the remaining text only if it wins a blinded ablation. A recipe, not a result. [Lauren Tan, A prompt to audit agent-facing text](https://x.com/poteto/status/2128595523787431957)
- With one frozen model, the top six of eight coding harnesses finished within 1.31 points of each other while spending up to 2.3 times as many tokens per task. A vendor report. [MiniMax Code](https://arxiv.org/abs/2612.13801v1)

### 14. Keep long-running state outside the context

For work that runs for hours or days, keep a progress log, commit clean checkpoints, and track open work in a place every agent can read.

- Resume from a progress log and a clean commit instead of a plain restart. [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- A multi-agent proof of Fermat's Last Theorem worked only after the agents moved to a platform that tracks a graph of theorem statements, because earlier attempts lost track of the project. [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)

### 15. Retest after you change the model

A harness, skill or improvement tuned with one model can fail with another. Rerun the keep rule when the model changes, and before adopting a harness someone else tuned.

- A self-evolved skill helped one model and broke another: on one task a stronger model answered 62.0% without it and 13.6% with it. [Which Failure Does an Intervention Repair?](https://arxiv.org/abs/2611.29290v2)
- An improver got better at improving with GPT-4 and degraded with weaker models. [STOP receipt](receipts/stop.md)
- With other models, ADAS averaged below plain chain-of-thought in one competing group's rerun. [ADAS receipt](receipts/adas.md)

### 16. Do not expect an improver to keep improving itself

Letting the agent edit the routine that edits it has little support so far. If the project does this, compare each new improver with the old one on the same targets and budget, and be ready to freeze it.

- Evolved editors raised validation scores but did not consistently make better edits than the initial editors at a matched budget. [Waiting for Gödel receipt](receipts/hyperagents-rerun.md)
- Over eight rounds gains did not accumulate; on one benchmark, freezing the improver halfway gave the strongest final result. One run per configuration. [Improving the Improver](https://arxiv.org/abs/2612.14010v1)
- 14% of 100 trials of an agent that patches its own improvement routine ended below where they started. [Gödel Agent receipt](receipts/godel-agent.md)

## Map of the repository

| Path | What it holds |
| --- | --- |
| [README.md](README.md) | The list: receipts, then sources grouped by question. [简体中文](README.zh-CN.md) and [繁體中文](README.zh-TW.md) carry the same entries. |
| [receipts/](receipts/) | 16 close reads of one self-improvement claim each. Every receipt answers the same seven questions and records who checked the result. |
| [compare.py](compare.py) and [docs/your-first-receipt.md](docs/your-first-receipt.md) | A before-and-after comparison on the same task IDs: which tasks flipped, and a sign-test p-value. Standard library only. |
| [site/build.py](site/build.py) | Builds the [website](https://orangejustin.github.io/awesome-rsi-receipts/) and `sources.json`, a machine-readable copy of every source: section, kind, link, organisation, receipt and the one-line summary. Run `python3 site/build.py` and read `_site/sources.json`, or fetch it from the website. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | What it takes for a source to be listed. |

The README sections are grouped by the question they answer, not by topic; their headings are listed in its [Contents](README.md#contents).

## Editing this repository

If you were asked to change this repository rather than use it:

- Read [CONTRIBUTING.md](CONTRIBUTING.md). Every source line says what the source found and where its evidence stops; arXiv links carry a version; figures are quoted from the source only.
- A new source goes in the same section of all three READMEs, and the counts line must match. Run `python3 receipts.py lint && python3 receipts.py ledger && python3 -m unittest discover` before you commit.
- When you add or change a source that a rule above cites, check that the rule still says what the source says.
