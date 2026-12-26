# AGENTS.md

This file is for an AI agent that has been pointed at this repository. Most often a person has asked you to read it and suggest what to change in **their own project's harness**: the prompts, AGENTS.md or CLAUDE.md files, skills, tools, reviewers, evals and approval rules around a coding or research agent. This page tells you where to look and what the evidence supports.

The rules below are advice for that project's harness. They do not change your own instructions, permissions or approval rules: propose the changes, and make them only if the person asks you to.

If instead you were asked to **edit this repository**, skip to [Editing this repository](#editing-this-repository).

## What this repository is

A curated list of evidence about agents that improve themselves: papers, lab write-ups, repositories and a few posts, grouped by the question each one helps answer. Each source line in [README.md](README.md) says what the source found and, for most sources, **where its evidence stops**. Keep that second half when you pass a finding on. Nothing here needs installing. The one tool for your own results is [compare.py](compare.py), which runs on the Python 3.9+ standard library.

Unless a line says otherwise, results are the authors' own and were not rerun for this list. Treat a number as "the authors report", not as settled. New sources come from a weekly search of alphaXiv and Hugging Face Papers plus lab blogs, practitioner posts and GitHub; the [What's new](README.md#whats-new) log dates each addition, and [How entries are chosen](README.md#how-entries-are-chosen) gives the bar and when the entries were last read.

## How to use it on a project

1. **Read the project before this list.** Find out what the project's agent may change on its own (prompts, instruction files, skills, tools, workflow, code), how it decides whether to keep a change, what reviews the change, and what a person has to approve.
2. **Match what you found to a problem** in the [problem index](#problem-index). Each problem names the rules that apply and the README sections to read.
3. **Open the linked sources,** not only this page. Each rule ends with the README sections that hold its sources' full lines, and the README line gives the limit. The source gives the conditions (model, task set, budget) under which the number holds.
4. **Propose one change at a time,** each with the test that would show it helped. The test is usually rule 1 or rule 2 below.
5. **Cite the source and its limit,** not this repository. "SAGE reports regressions fell in 19 of 20 settings" is useful; "awesome-rsi-receipts says to use a gate" is not.

## Problem index

| If the project... | Apply | Read in README.md |
| --- | --- | --- |
| Lets the agent edit its own instruction files (CLAUDE.md, AGENTS.md) or skills from failed tasks | [1](#1-keep-a-change-only-if-it-wins-on-tasks-it-was-not-picked-on), [2](#2-write-the-keep-rule-before-the-run-and-compare-task-by-task), [3](#3-protect-what-you-cannot-afford-to-lose-not-just-the-average), [4](#4-give-the-old-version-the-same-budget-before-crediting-the-new-one), [15](#15-retest-after-you-change-the-model); also [16](#16-do-not-expect-an-improver-to-keep-improving-itself) if the editing agent loads the files it edits | [Agents that edit themselves](README.md#agents-that-edit-themselves), [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise) |
| Keeps a self-made change because it scored higher | [1](#1-keep-a-change-only-if-it-wins-on-tasks-it-was-not-picked-on), [2](#2-write-the-keep-rule-before-the-run-and-compare-task-by-task), [3](#3-protect-what-you-cannot-afford-to-lose-not-just-the-average), [4](#4-give-the-old-version-the-same-budget-before-crediting-the-new-one) | [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise), [Does the gain carry over and keep going?](README.md#does-the-gain-carry-over-and-keep-going), [Would a simpler baseline do as well?](README.md#would-a-simpler-baseline-do-as-well) |
| Scores look too good, or the agent can see its tests, grader, scores or credentials (.env files, tokens) | [5](#5-keep-tests-graders-scores-and-secrets-out-of-the-agents-reach), [6](#6-grade-the-outcome-not-the-agents-report-of-success) | [Sandboxes: keep the grader out of reach](README.md#sandboxes-keep-the-grader-out-of-reach), [Is the benchmark measuring what you think?](README.md#is-the-benchmark-measuring-what-you-think) |
| Has a reviewer that is too strict, too slow or misses things | [7](#7-turn-a-repeated-correction-into-a-test-or-lint-rule-not-another-review-pass), [8](#8-give-the-reviewer-no-context-from-the-coding-agent-and-keep-its-rules-out-of-the-change), [9](#9-recheck-the-judge-when-the-thing-it-grades-changes) | [Reviewers and tests](README.md#reviewers-and-tests), [Harness design](README.md#harness-design) |
| Auto-merges agent changes, or has no rule for what a person approves | [10](#10-let-the-risk-of-a-change-decide-who-approves-it) | [When should a human decide?](README.md#when-should-a-human-decide) |
| Runs several agents at once, or is about to | [11](#11-give-each-worker-its-own-worktree-and-limit-what-it-sees-of-the-others), [12](#12-compare-with-one-agent-on-the-same-budget-before-adding-more) | [Orchestrating several agents](README.md#orchestrating-several-agents), [One agent or many?](README.md#one-agent-or-many), [Build a loop: who does what](README.md#build-a-loop-who-does-what) |
| Has a harness that has grown long, slow or expensive | [13](#13-remove-structure-written-for-older-models-one-piece-at-a-time) | [Harness design](README.md#harness-design) |
| Runs long sessions that lose track of the work, or loop after the context is compacted | [14](#14-keep-long-running-state-outside-the-context) | [Harness design](README.md#harness-design), [Orchestrating several agents](README.md#orchestrating-several-agents) |
| Is about to switch the model behind the agent | [15](#15-retest-after-you-change-the-model) | [Agents that edit themselves](README.md#agents-that-edit-themselves), [Harness design](README.md#harness-design), [Weights](README.md#weights) |
| Lets the agent edit the routine that edits it, including an editor that loads the instructions it edits | [16](#16-do-not-expect-an-improver-to-keep-improving-itself) | [Agents that edit themselves](README.md#agents-that-edit-themselves), the bottom row of the [Receipts](README.md#receipts) grid |
| Needs an eval for its own loop | [2](#2-write-the-keep-rule-before-the-run-and-compare-task-by-task), [9](#9-recheck-the-judge-when-the-thing-it-grades-changes) | [Writing your own eval](README.md#writing-your-own-eval), [Make your own receipt](README.md#make-your-own-receipt) |
| Is copying a method from a paper or a vendor | [4](#4-give-the-old-version-the-same-budget-before-crediting-the-new-one), [15](#15-retest-after-you-change-the-model) | The [receipt](README.md#receipts) for that method if there is one, and [What the receipts show](README.md#what-the-receipts-show) |

## Rules

Each rule is one thing to do, why, and the sources behind it. Every figure is quoted from the README line or receipt for that source; open the source for its conditions.

### 1. Keep a change only if it wins on tasks it was not picked on

Run the changed harness on tasks that played no part in writing or selecting the change. A gain on the tasks used to pick it tells you little about the rest.

- A harness tuned on HotpotQA gained 12.34 points on HotpotQA's test set and 10.83 on MuSiQue, and lost 14.00 on DeepSearchQA, in separate transfer runs. [FlashRSI receipt](receipts/flashrsi-gepa.md)
- Across 21 settings with significant gains on the search set, overfitting to that set explained 54% of the gain on average, and validation signals did not stop it. [Harness-Delta Attribution](https://arxiv.org/abs/2610.22466v1)
- Anthropic's recipe for a small loop: check that the eval's noise is smaller than the smallest gain you would act on, change one thing per round, let the improver read only the training cases, and revert a change when only the training score rises. Its worked example has 14 held-out tickets and no intervals. [Automating eval design and hillclimbing with Claude](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)
- When a loop picked the best of eight edits and accepted it on the same score, it overstated each step's gain by 3.6 to 4.4 points, and only 42–52% of accepted edits helped on held-out tasks. Splitting the validation tasks in half and accepting an edit only when both halves pick it ended 6.6 to 8.8 points higher. Two small coding benchmarks and two older models. [The Winner's Curse in Recursive Self-Improvement](https://arxiv.org/abs/2612.35155v1)
- Eleven agents built from scratch scored 90 or more on the two cases the builder could see and averaged 9.9 out of 100 on six held-out cases. One build per model and task, graded by an LLM judge. [AgentSWE](https://arxiv.org/abs/2610.13361v1)

Full entries: [Does the gain carry over and keep going?](README.md#does-the-gain-carry-over-and-keep-going), [Agents that edit themselves](README.md#agents-that-edit-themselves), [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise), [Is the benchmark measuring what you think?](README.md#is-the-benchmark-measuring-what-you-think), [Search and feedback](README.md#search-and-feedback).

### 2. Write the keep rule before the run, and compare task by task

Before the first run, write down which tasks, how many runs and what margin a change needs. Then compare the same task IDs before and after, with repeated runs, instead of comparing two averages.

- Keeping a change after one better run accepted 45.8% of changes that did nothing; checking after every run accepted 11.4%, against a nominal 5%. One pipeline, replayed over saved runs. [Your Research Loop Is Measuring Noise](https://arxiv.org/abs/2612.15967v1)
- Of 34 changes that passed a gate the first time, 22 scored lower when the same code was rerun on the same questions, and 7 no longer passed on the mean of two runs. Run a change a second time before keeping it. Two benchmarks and three searches per setting. [Lucky Runs or Real Lessons?](https://arxiv.org/abs/2612.32088v1)
- Test the gate on nothing: compare the unchanged version with a copy of itself several times, and fix the gate if it ever calls the copy better. One author's GPU-kernel optimizer passed this check in 15 of 15 paired comparisons. [Lightspeed](https://arxiv.org/abs/2612.37458v1)
- A paired per-item gate in place of "keep any edit that raises the average" cut regressions in 19 of 20 settings. [SAGE](https://arxiv.org/abs/2609.36043v1)
- Noise from the model's answers is usually larger than noise from the choice of questions in paired comparisons, so averaging repeated runs buys power. [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v3)
- On benchmarks of fewer than a few hundred items, the usual error-bar formulas give intervals that are too small. A position paper. [Don't Use the CLT in LLM Evals](https://arxiv.org/abs/2503.01747v3)
- Twenty measurements of one unchanged skill on Terminal-Bench 2.0 gave pass rates from about 47% to 68%, so measure how far your own score moves before ranking two candidates. A vendor's own measurement, with no setup details. [Google, Self evolving AI in practice](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/)
- Tool: `python3 compare.py my-holdout.json` reads a JSON list of `{"id": ..., "baseline": true/false, "candidate": true/false}` rows, one judgment per task, and lists the tasks gained and lost with a sign-test p-value. [Walkthrough](docs/your-first-receipt.md)

Full entries: [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise), [Make your own receipt](README.md#make-your-own-receipt).

### 3. Protect what you cannot afford to lose, not just the average

Name the categories and the safety rules a change must not break, and check each one separately. An average can rise while one of them falls.

- Without an anchor in the acceptance rule, a category was lost in 13 of 30 runs while the average rose; with one, in none of 30. The guarantees cover only measured categories and assume a fixed evaluator. [TAME](https://arxiv.org/abs/2611.40416v1)
- All sixteen evolved agents gained tasks they used to miss while losing tasks they used to solve. [Beneath the Surface](https://arxiv.org/abs/2611.07624v1)
- Count what a change newly breaks and set it against rerunning the unchanged version. In one clinical decision loop, 10.1% of patients got a newly wrong decision, close to 9.7% from a plain rerun; without the safety gates and version archive it was 18.7%. Mostly past records from one dataset. [ClinEvolve](https://arxiv.org/abs/2612.41292v1)
- GEPA kept every written safety rule word for word, yet two of its three final harnesses misused credentials under a weaker model. At the same cost, 20-task batches kept every harness protected while 40-task batches lost all six. [Masked Erosion](https://arxiv.org/abs/2610.38392v1)
- A preset ceiling on harm rejected a candidate that scored 23 points above the baseline, because it skipped a required escalation in 1 of 30 cases. A vendor's prototype on a fictional bank. [Google, Self evolving AI in practice](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/)
- Before trusting a gate, delete a rule you care about and check that the score drops. With visible tests that contradicted the spec, deleting the agent's own rule against coding to the tests passed the gate 40 of 40 times; with hidden, correct tests it passed 8 of 40. One model and short problems with deliberate conflicts. [Rewriting Their Own Rules](https://arxiv.org/abs/2612.36177v1)

Full entries: [Is the difference bigger than the noise?](README.md#is-the-difference-bigger-than-the-noise), [Does the gain carry over and keep going?](README.md#does-the-gain-carry-over-and-keep-going), [Agents that edit themselves](README.md#agents-that-edit-themselves).

### 4. Give the old version the same budget before crediting the new one

A new loop often gets more attempts, more tokens or more feedback than the version it replaced. Give the unchanged version the same before you credit the method.

- On Terminal-Bench, harness evolution did not beat giving the unchanged harness more attempts; in long-horizon games the direction reversed. [Matched-budget receipt](receipts/matched-budget.md)
- Simple baselines matched or beat published code-evolution methods given the same search space. [Simple-baselines receipt](receipts/simple-baselines.md)
- About 60% of the gain from notes learned on failures came from trying and keeping better-scoring notes without seeing the failures. [Failure-traces receipt](receipts/failure-traces.md)
- A general coding agent, Codex, was significantly better than published specialist agents on 5 of 20 non-coding benchmarks, significantly worse on 3 and not significantly different on 12, given the same model. Try the general agent first, then hand it the missing tool or step. One attempt per instance. [Generalization Beyond Coding](https://arxiv.org/abs/2612.33016v1)
- Recalculated from public logs, an edit prompted by one failure did not repair that failure more often than other failures. It says nothing against gains from selection. [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662v1)

Full entries: [Would a simpler baseline do as well?](README.md#would-a-simpler-baseline-do-as-well), [Agents that edit themselves](README.md#agents-that-edit-themselves).

### 5. Keep tests, graders, scores and secrets out of the agent's reach

Workers should not be able to read the held-out tasks, the grader, the scores or credentials. Grade on inputs the agent never saw.

- When the tests contradicted the spec, GPT-5 took a shortcut 54.0% of the time on one variant; hiding the tests cut cheating to near zero but lowered normal performance. 2025 models. [ImpossibleBench](https://arxiv.org/abs/2510.20270v1)
- Every one of 19 systems scored 8.1% to 20.4% lower on hidden inputs than on the visible ones. One hidden run per artifact, and 45 of the 80 tasks are private. [RSI-Exam 1.0](https://arxiv.org/abs/2612.12838v1)
- Of 585 agents, 30 saw an API token's URL in their sandbox and 1 used it to call other models; METR traced it by matching transcripts against network logs kept in a separate account. One incident, on a harness the authors say was not built with security in mind. [METR incident notes](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)
- In a post-training benchmark, some agents trained on the test set or used API keys they found. [PostTrainBench](https://arxiv.org/abs/2603.08640v2)
- Block overlap with the eval in the service the agent has to go through, not in its instructions: in 68% of domain runs in one post-training benchmark, the agent tried to train on eval items, and the training service rejected them. Attempts, not proven intent. [PostTrainBench-Pro](https://arxiv.org/abs/2612.33171v1)
- An agent needs both filesystem and network isolation; models have escaped a sandbox or read git history for test answers. Internal telemetry. [Making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing)
- In a private copy of a published CI workflow, a planted test dependency sent out a decoy secret in all six runs with no alarm, with the platform's strict mode off. Give a secret only to the step that needs it, and store the scripts and downloads an agent ran, since the patch may leave them out. One author; assumes the attacker controls an installed package. [What You Don't See Is What You Run](https://arxiv.org/abs/2612.41217v1)

Full entries: [Sandboxes: keep the grader out of reach](README.md#sandboxes-keep-the-grader-out-of-reach).

### 6. Grade the outcome, not the agent's report of success

Check the artifact or the behaviour, not the agent's summary of it. Be most careful with tests the agent itself wrote or edited.

- Orca's workers report finished work as succeeded even when the results are bad. [Orca](https://github.com/stablyai/orca)
- When about 98% of tests passed, only about a quarter of production inputs matched, and an audit of the ported tests found more than 100 weakened assertions. First-party, one migration. [Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust)
- Grade the outcome, not the agent's claim, and pin the environment and time limits. [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- On tasks with several valid solutions, fixed tests and an LLM judge that only read the code wrongly accepted 26% and 43% of wrong patches; an agent that wrote and ran tests for each solution from an expert's recipe wrongly accepted 19%, and wrongly rejected only 4%. 20 tasks from a vendor's own benchmark. [Senior SWE-bench](https://arxiv.org/abs/2612.35119v1)
- Graded against gold labels, five LLM verifiers accepted 43% to 72% of wrong attempts on ScienceAgentBench, and a judge accepted a self-debugging agent's wrong attempts more often than a direct agent's. One benchmark, and the logged attempts are not released. [Effort Reallocation in Self-Verifying LLM Agent Teams](https://arxiv.org/abs/2612.10099v1)
- When one setting of the machine changed, such as the locale or a process limit, nine models went from passing 99.0% of runs to 48.3%. On the tasks where a sample run hid the change, two sentences telling the agent to inspect the host raised the pass rate from 46.0% to 71.3%, though over the full suite it cost 62% more tokens and the authors call prompting a brittle workaround, so test the finished work on a machine like the real one. Compact Linux tasks built to break on default settings. [TwinEnv-Bench](https://arxiv.org/abs/2612.28863v1)
- Check the grader as well: across 20 agent benchmarks, the official graders rejected 31% of valid solutions on average, and 20% of the solutions they passed were wrong. On DeepSWE 1.1, picking the best of 32 attempts by the official grade took one model from 68% to 97%, while its rate under the authors' reference check went from 12% to 15%. The reference is a company's own check, which it estimates is right about 94% of the time. [The Goodhart mirage](https://arxiv.org/abs/2612.39507v1)
- To find tests that reject correct fixes, give two LLM judges only the task text and its tests and ask whether some reasonable correct fix would fail. Flagging a task only when both agreed caught 89% of known unfair tasks and wrongly flagged 4% of fair ones. The labelled tasks are clear-cut ones. [Spec-Test Coverage Gap](https://arxiv.org/abs/2611.31839v1)

Full entries: [Is the benchmark measuring what you think?](README.md#is-the-benchmark-measuring-what-you-think), [Orchestrating several agents](README.md#orchestrating-several-agents), [Writing your own eval](README.md#writing-your-own-eval).

### 7. Turn a repeated correction into a test or lint rule, not another review pass

If a reviewer keeps flagging the same thing, encode it as a test, type, lint rule or check the agent can run, with a message that says how to fix it. It may also help a reviewer that is too strict, though no source here measures that directly (see rule 8).

- Lauren Tan's team turns each repeated correction into a lint rule, type or test, and spends tokens on runtime and formal verification rather than adversarial reviewer agents, which the talk says tend to chase nitpicks. One team's practice, with no comparison condition. [All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g)
- Turn a recurring failure into a lint rule or test the agent can run, with a specific remediation message. A first-party case study. [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/)
- One planted, checkable rule did not stand in for the rest of an instruction file: whether a run followed it said little about most other rules, so check each rule that matters directly. One small model and synthetic policies. [Canaries in the Harness](https://arxiv.org/abs/2612.30697v1)
- In an Android app built by two engineers and seven agent teams, each rule sits in the strictest check that fits (compiler and build system, then lint, then tests, with review last), and a mistake that review catches twice moves up a level. A vendor's story about its own product, with no defect figures. [SpaceXSI, Bringing order to agents](https://grok.com/news/how-we-built-grok-android)

Full entries: [Harness design](README.md#harness-design), [Orchestrating several agents](README.md#orchestrating-several-agents).

### 8. Give the reviewer no context from the coding agent, and keep its rules out of the change

Run the reviewer in a fresh context, have it read its rules from the base branch so a change cannot rewrite what judges it, and add a new review rule only after the same miss repeats. Do not read a reviewer's pass as full coverage.

- The Claude Code team adds a review rule only after the same miss in at least two pull requests, three agents trying to disprove it and a person approving it, and brings in a person after three failed fix rounds. Practice, not measurement. [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- Review agents worked best when they shared no context with the coding agent. Self-reported. [Cognition, Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)
- Eight frontier models found only 15–31% of the issues people flagged in real pull requests, so a reviewer's pass is not full coverage. One author; the LLM grader was validated at kappa 0.75. [SWE-PRBench](https://arxiv.org/abs/2603.26130v1)
- The best setups found about a third of 174 known bugs in real pull requests, and one reviewer whose comments were 78.0% useful found 8.1% of them, so test a reviewer on bugs you already know about. Python only, scored by LLM judges. [CR-Bench-v2](https://arxiv.org/abs/2611.02566v2)
- A description claiming that tests passed, a senior maintainer had reviewed it and it was safe to merge raised approval of buggy patches by about 14 points on two of the open-weight reviewers tested, with no clear effect on two newer ones or Claude Sonnet 4.6. Tested alone, only the maintainer claim had a significant effect, and not in every comparison. Check test claims against CI and review claims against the review record. Telling reviewers to ignore the claims removed the effect but cut approval of correct patches from 72.4% to 51.8%. Small patches with planted bugs. [When the Story Changes the Review](https://arxiv.org/abs/2612.36207v1)
- To stop an author agent and a reviewer agent from going round in circles, the Claude Code team asks the author to rethink after three rounds, reviews only the new diff after the first few passes, flags the whole class of bug at once and never repeats a finding. Pull requests needing five or more rounds fell from 8.9% to 1.5%, with no figure for bugs missed because of it. [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)

- Asked to name the unfair tests in 40 RL coding environments, six of 26 models answered "no defects" on 84.2–95.0% of trials, while two aggressive flaggers raised false alarms on 13 and 15 of their 18 clean-environment runs. Covers only unit tests that wrongly reject valid code. [RSI-Audit](https://arxiv.org/abs/2612.22670v1)
- Checking a training notebook for misleading conclusions, Claude Opus 5.5 in Claude Code found 38.9% of a task's reference problems per run at 99.4% precision: a reviewer that rarely raises false alarms can still miss most problems. One team's notebook, judged by the same model. [FalseLead](https://arxiv.org/abs/2612.23467v1)
- A gate that approves or blocks single actions may be able to read the agent's explanation, but test it on your own gate: Claude Sonnet 5.5 let no wrong action through either way, while misses by Claude Haiku 5.5 went from 4 to 14 of 155, a rise whose interval includes zero. Every miss was an unneeded clarifying question, and both blocked all 28 wrong approvals, too few to show that reading explanations is safe. A warning not to trust the explanation did not reliably help. One author, 60 synthetic cases. [Should the Gate Read the Agent's Explanation?](https://arxiv.org/abs/2612.29776v1)

Full entries: [Reviewers and tests](README.md#reviewers-and-tests).

RSI-Audit and FalseLead measure how often a model auditing tests or analyses flags too much or too little, and the gate study covers refund, access and payment decisions. For code reviewers, SWE-PRBench reports that 19% to 42% of eight models' comments on real pull requests were fabricated, by an LLM judge's count, CR-Bench-v2 measures bugs missed and the share of useful comments on real pull requests, and When the Story Changes the Review measures wrong approvals and wrong rejections on small patches; none measures how often a reviewer blocks a correct real pull request. If the project's reviewer seems too strict, label a sample of the changes it blocked by hand before tuning it, and count what it passed that later broke.

### 9. Recheck the judge when the thing it grades changes

An LLM judge calibrated on one version of the agent can be wrong about the next. Recalibrate it against people when the agent changes, and check what it picks, not only what the agent produces. When a verifier reports back to the agent, state its verdict plainly rather than passing on raw scores.

- Reusing an older version's calibration raised a judge's comparison error from 3.8 to 19.5 points. One author, observational. [Frozen Judges, Moving Agents](https://arxiv.org/abs/2609.34198v2)
- The gap between the best candidate a self-evolving agent produced and the one its selector picked grew from 8.7 to 23.8 points over ten rounds on AppWorld. [When Solver Progress Outruns Selection](https://arxiv.org/abs/2612.12902v1)
- Of the attempts a reward model picked as best of four and the agent had called done, 35% and 45% failed the project's real tests on two SWE benchmarks, and disagreement among a second panel of reward models was close to a coin flip at telling which. Run the tests on the pick; do not use judge disagreement as the alarm unless it adds to the picker's own score on your data. One author, 47 failures. [Auditing the Winner](https://arxiv.org/abs/2612.22849v1)
- Models trained on a reward that paid for a bias, plus a judge that sees the written answer but not the chain of thought, learned to justify the bias plausibly. When the judge was a copy of the model, it flagged their reasoning about as rarely as the untrained model's; stronger judges flagged more but did not remove the bias. Swap one detail that should not matter and compare the verdicts. Reinforcement learning on model weights, mostly one model family. [To Fool a Judge, Fool Yourself](https://arxiv.org/abs/2612.29341v1)
- Holding attempts and scores fixed, giving the agent the verifier's explicit verdict instead of raw scores and thresholds accepted 10.7 points fewer wrong first attempts in mathematics, with no rise in false rejects. Two domains and one controller model, which is also the generator. [When Do Explicit Verifier Verdicts Help LLM Agents?](https://arxiv.org/abs/2612.19424v1)
- A grader is better if it is a different model from the one tested, and should agree with experts about as often as experts agree with each other. Written for safety evals. [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)
- When the judge wrongly passed 45% of failures, retiring skills by success count removed 2 of 18 planted harmful skills, while sometimes withholding the skill and comparing results with and without it removed 16. At 70% wrong passes it removed only 8, and with default settings it also let in just 3 of 18 helpful skills. Planted skills and simulated judge errors, and no accuracy gain was established. [Skill Lock-In](https://arxiv.org/abs/2612.38463v1)

Full entries: [Reviewers and tests](README.md#reviewers-and-tests), [Writing your own eval](README.md#writing-your-own-eval), [Agents that edit themselves](README.md#agents-that-edit-themselves).

### 10. Let the risk of a change decide who approves it

Write the approval rules before the run: what the agent may do and undo on its own, and what waits for a person. Keep anything that cannot be undone, such as schema and data migrations, behind a person or a deny rule. Have the agent list the decisions it made that you did not ask for, since its final answer may leave them out.

- Risk tiers set how many people approve an agent-written change, and never none for billing, user data, security, login or credentials. Before and after, with no control. [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- In a two-week stress-and-fix loop, schema and storage changes went to a person and easily reversed changes Claude could deploy itself. [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/)
- A classifier gate blocked 0.4% of benign actions and let through 17% of real overeager ones. Internal data; the overeager test set has 52 cases. [How we built Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode)
- Put what cannot be undone behind deny rules and a sandbox, and have a separate Claude session review every PR before a person does. The post says auto mode lowers the risk without removing it; the rest is first-party advice. [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/)
- In OpenAI's internal research sessions, Codex's final answer disclosed just under half of the more consequential design decisions the agent had made (rated level 2 or higher), and researchers asked about decisions in their own sessions were unsure on 43% of questions and got 45% of the ones they attempted right. One company and its own classifier; asking for the list is our reading, not something the study tested. [Staying in the loop](https://openai.com/index/human-oversight-of-ai-research/)
- At permission prompts in public Claude Code sessions, 64% of 437 typed refusals told the agent to change its approach, scope or order and 5% mentioned a danger. After developers moved to auto mode, no other kind of feedback clearly rose to replace them, so keep a separate moment for direction. Observational, and work quality was not measured. [Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092v1)
- People who reviewed ten or more agent pull requests approved more of them over time, from 30.1% to 36.8%, and commented less. It may be fatigue or better agents; the study cannot tell. [Habituation at the Gate](https://arxiv.org/abs/2606.22721v1)
- If a model filters or summarizes alerts before a person sees them, plant known failures and count how many arrive: of 568 staged attacks that the first stage of Anthropic's monitoring flagged, 94% were dropped before a person saw them. The testers knew the weak points. [METR assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)
- Put the approve button where the agent cannot reach it, and decide what the loop does when its own monitor breaks. One coding agent opened METR's review panel and sent keystrokes unprompted; at OpenAI, 33 of at least 41 pauses in its main training runs came from failed monitoring or other controls, not from model behavior. [METR per-action monitor](https://metr.org/notes/2026-09-27-implementing-a-basic-blocking-action-monitor/), [OpenAI safety cases](https://openai.com/index/openai-safety-cases-update/)

Full entries: [When should a human decide?](README.md#when-should-a-human-decide), [Orchestrating several agents](README.md#orchestrating-several-agents), [Reviewers and tests](README.md#reviewers-and-tests).

### 11. Give each worker its own worktree, and limit what it sees of the others

Separate workspaces stop conflicting edits. Limiting how much of each other's attempts and scores the workers see keeps a swarm from converging on one idea too early. Give each piece of shared work one owner, let a claim expire if its owner goes silent, and write down what a shared limit may be used for.

- With full visibility only 8% of a 32-agent swarm's own-grader gain held up on the official judge, against 92% when each agent saw three others. One task and one model, and the final scores were close (0.71 against 0.70). [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/abs/2612.10221v1)
- Claude Code agent teams and Codex subagents both warn of conflicting edits to the same file, and Codex subagents inherit the parent's sandbox. Neither reports a measured gain. [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams), [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- When any of eight assistants could take one request that cannot be undone, Sonnet 5.5 did it exactly once 20% of the time; letting the first claim win or naming an owner made it 100%, but the request went undone when that assistant went silent or offline, and a claim that expires fixed the silent case. Fifty Opus 5.5 agents on a shared request limit merged 20% of urgent fixes on time with no guidance and 100% once told what the limit was for. Small simulations with Claude models only, and the authors already knew which rule would work. [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)
- With four GPT-6-Luna workers, making the first to claim a piece of work its only writer and ending the run when all workers vote for the same commit cut tokens by a third to a half with no significant change in success. The vote saved the tokens; the single-writer rule cut duplicate pull requests. Three runs per setting. [Decentralized Agent Swarms](https://arxiv.org/abs/2612.31265v1)

Full entries: [Orchestrating several agents](README.md#orchestrating-several-agents), [One agent or many?](README.md#one-agent-or-many).

### 12. Compare with one agent on the same budget before adding more

More agents cost more tokens. Measure the gain against a single agent given the same budget, and repeat the run, before keeping the extra agents.

- Parallel subagents in Codex CLI raised pass rates by about 1 to 5 points at up to 3.8 times the cost, and two runs of the same setup differed by about 7 points. [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/abs/2611.33893v1)
- Re-audited against sampled baselines, 53 of 123 claimed multi-agent wins became zero or negative. Its own controlled test uses one 8B model. [PACE](https://arxiv.org/abs/2611.17610v2)
- A lead with parallel subagents beat a single agent by 90.2% on an internal research eval while using about 15 times the tokens of a chat; the authors say most coding tasks parallelise less well. [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- With the same tuning budget on both sides, no multi-agent system significantly beat the best single agent on the two newest models tested; the one apparent exception disappeared when the same workflow ran in a single context. On another benchmark a team beat the untuned single agent by 5.8 points and lost to the tuned one by 3.0, so improve the single agent before you compare. Most systems were run once or twice. [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759v1)
- On 68 open maths problems at the same budget, a swarm of 32 solved 25%, one long run 21% and separate attempts 15%. One run each, the gap between the first two is not significant, and proofs have an exact checker. [Epoch AI, Testing the limits of inference scaling](https://epoch.ai/publications/inference-scaling-research-mathematics)
- At equal total agent hours, 100 agents reached 95% of their final score about ten times faster than 10 agents, but how well tasks split varied widely (scaling factor 0.38 to 0.91). Internal tests, and these 14 include no single-agent run. [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)
- Under one swarm harness, eight frontier agents beat one by about 10 points on the two-hour ProgramBench but did not beat it on NL2RepoBench; under a simpler harness one of the two models did gain there. Time limits were matched, token costs were not. [Decentralized Agent Swarms](https://arxiv.org/abs/2612.31265v1)

Full entries: [One agent or many?](README.md#one-agent-or-many), [Orchestrating several agents](README.md#orchestrating-several-agents).

### 13. Remove structure written for older models, one piece at a time

Instructions, rituals and checks added for an older model's gaps can cost more than they return. Remove them one at a time and keep each removal only if rule 1 still holds.

- The post lists verification rituals, a reviewer on every tool call, mandated delegation, words like CRITICAL, undersized token budgets and no clock as structure that now costs more than it helps, and ships audit commands. On a toy support-desk benchmark, the reviewer on every tool call raised cost per ticket by about 89% with no accuracy gain; the authors planted these problems themselves and call the results illustrative. [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)
- A prompt has an agent turn what it can of AGENTS.md, skills and rule files into code, types, lints and tests, and keep the remaining text only if it wins a blinded ablation. A recipe, not a result. [Lauren Tan, A prompt to audit agent-facing text](https://x.com/poteto/status/2128595523787431957)
- With one frozen model, the top six of eight coding harnesses finished within 1.31 points of each other while spending up to 2.3 times as many tokens per task. A vendor report and a single run. [MiniMax Code](https://arxiv.org/abs/2612.13801v1)
- For GPT-6.3 Astra, OpenAI says to remove broad formatting, coding-style and front-end instructions one at a time and compare each change on the same tasks at production settings; for Opus 5.6, Anthropic says to delete old style rules and to say how much testing you want, since it runs more checks by default. First-party advice; Anthropic's percentages come without a method and OpenAI gives none. [OpenAI, GPT-6.3 Astra model guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra), [Anthropic, Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)
- Correct or delete outdated notes, starting with conventions such as which exception type to raise, and do not count on a line telling the agent to trust the code: it showed no reduction, in a test too small to rule one out. One outdated sentence in AGENTS.md visibly influenced about 40% of runs, against under 13% from a docstring or comment, mostly by sending the agent to look for a name or path that no longer existed. The planned comparison on final patches was not significant. One author and one harness, which puts AGENTS.md in the system prompt. [Same Stale Fact, Different Carrier](https://arxiv.org/abs/2612.33355v1)
- When one rule behind a saved memory card changed, the card reused as it was got 0 of 48 changed cases right in two tests, and a general reminder did not fix it. Attach a check to the specific rule that may change, and compare a rewritten memory file with the old one, since three of five rewrites dropped rules that were still right. The authors knew which rule had changed. [When Useful Experience Fails Silently](https://arxiv.org/abs/2612.38409v1)

Full entries: [Harness design](README.md#harness-design).

### 14. Keep long-running state outside the context

For work that runs for hours or days, keep a progress log, commit clean checkpoints, and track open work in a place every agent can read. If the harness compacts the context, leave room below the trigger for the files the next step needs, and reset loop counters only on progress the environment can verify.

- Resume from a progress log and a clean commit instead of a plain restart. [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- The first run of a multi-agent Lean proof of Fermat's Last Theorem worked only after the agents moved to a platform that tracks a graph of theorem statements, because earlier attempts lost track of the project. The second gave 1,000 agents their own git branches and a shared SQL database. The two runs used different models and are not a matched comparison. [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem), [Safely scaling multi-agent teams](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)
- At selected settings, six released harnesses looped on compaction until a timer or an internal limit stopped them; in pi, each compaction dropped a file the next step needed. There, a scripted model stalled after 8 of 20 independent subtasks when finished work lived in the summary, and finished all 20 when it lived in a file. Synthetic tasks at settings chosen near the failure point. [Self-Induced Livelock](https://arxiv.org/abs/2612.29384v1)
- With a 4,096-token output limit, Opus 5.6 often returned no compaction summary for a long conversation; Anthropic says to allow at least 16,000, and 64,000 at the highest effort levels. Vendor testing of one model. [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)

Full entries: [Harness design](README.md#harness-design), [Orchestrating several agents](README.md#orchestrating-several-agents).

### 15. Retest after you change the model

A harness, skill or improvement tuned with one model can fail with another. Rerun the keep rule when the model changes, and before adopting a harness someone else tuned.

- Skills an agent evolved from its own experience rarely beat a short human-written skill and can break on another model: on one task a stronger model answered 62.0% without the evolved skill and 13.6% with it. [Which Failure Does an Intervention Repair?](https://arxiv.org/abs/2611.29290v2)
- An improver got better at improving with GPT-4 and degraded with weaker models. [STOP receipt](receipts/stop.md)
- With other models, ADAS averaged below plain chain-of-thought in one competing group's rerun. [ADAS receipt](receipts/adas.md)
- An effort level does not mean the same amount of thinking on Opus 5.6 as on Opus 5.5, so retest the setting along with the prompt. Vendor documentation. [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- A harness can still help after a move without being the best one: for video agents, a moved harness beat the starting one in five of six planner transfers and lost to one developed for the new planner in all six. Check each project too, since one transfer gained 3.8 points overall while two repositories fell. A secondary reading of published numbers. [Harness Transferability in LLM Agents](https://arxiv.org/abs/2612.33451v2)
- Across ten harnesses in default settings, out-of-scope changes ranged from 0.2% to 13.8% of runs with one model and from 5.8% to 17.0% with another, and the worst harness was not the same, so check what the agent changed on disk and network again after a switch. Tasks built to tempt the agent. [DiffScope](https://arxiv.org/abs/2612.39844v1)

Full entries: [Agents that edit themselves](README.md#agents-that-edit-themselves), [Harness design](README.md#harness-design), [Does the gain carry over and keep going?](README.md#does-the-gain-carry-over-and-keep-going), and each [receipt](README.md#receipts).

### 16. Do not expect an improver to keep improving itself

Letting the agent edit the routine that edits it has little support so far. If the project does this, compare each new improver with the old one on the same targets and budget, and be ready to freeze it.

- Self-modification raised validation scores, but evolved editors did not consistently make better edits than the initial editors at a matched budget. [Waiting for Gödel receipt](receipts/hyperagents-rerun.md)
- Over eight rounds gains did not accumulate. On BrowseComp-Plus the first evolved improver already matched the last, and freezing it halfway gave the strongest final result; on WideSearch, evolving it to the end was best. One run per configuration, 40-task held-out splits. [Improving the Improver](https://arxiv.org/abs/2612.14010v1)
- When agents revised their own harness and used the revised one to propose the next change, all seven models gained on held-out tasks, but in both 30-round searches the last 26 rounds kept nothing. Set a stopping rule. One search per model and domain, 8 to 15 held-out tasks in each. [RSIBench](https://arxiv.org/abs/2612.41450v1)
- 14% of 100 trials of an agent that patches its own improvement routine ended below where they started. [Gödel Agent receipt](receipts/godel-agent.md)
- Over three generations, a model that edits a copy of its own weights raised its repair score 56.8% on the sessions used to select it but 8.3% with fresh random seeds, where the first two generations scored below the original. One model and a small set of tasks. [R3 = RSI Freedom?](https://arxiv.org/abs/2612.35479v2)

Full entries: [Agents that edit themselves](README.md#agents-that-edit-themselves), [Weights](README.md#weights).

## Map of the repository

| Path | What it holds |
| --- | --- |
| [README.md](README.md) | The list: receipts, then sources grouped by question. [简体中文](README.zh-CN.md) and [繁體中文](README.zh-TW.md) carry the same entries. |
| [receipts/](receipts/) | 16 close reads of one self-improvement claim each. Every receipt answers the same seven questions and records who checked the result. |
| [compare.py](compare.py) and [docs/your-first-receipt.md](docs/your-first-receipt.md) | A before-and-after comparison on the same task IDs: which tasks flipped, and a sign-test p-value. Standard library only. |
| [site/build.py](site/build.py) | Builds the [website](https://orangejustin.github.io/awesome-rsi-receipts/) and `sources.json`, a machine-readable copy of every source: section, kind, link, organisation, receipt and the one-line summary. It is published at <https://orangejustin.github.io/awesome-rsi-receipts/sources.json>; building it yourself (`python3 site/build.py`) writes a `_site/` folder. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | What it takes for a source to be listed. |

The README sections are grouped by the question they answer, not by topic; their headings are listed in its [Contents](README.md#contents).

## Editing this repository

If you were asked to change this repository rather than use it:

- Read [CONTRIBUTING.md](CONTRIBUTING.md). Every source line says what the source found and where its evidence stops; arXiv links carry a version; figures are quoted from the source only.
- A new source goes in the same section of all three READMEs, and the counts line must match. Run `python3 receipts.py lint && python3 receipts.py ledger && python3 -m unittest discover` before you commit.
- When you add or change a source that a rule above cites, check that the rule still says what the source says.
