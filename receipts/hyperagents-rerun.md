---
title: 'Waiting for Gödel: better scores, not better improvers'
question: 'Did the self-modified agent become a better improver, or only a better task solver?'
system: 'Waiting for Gödel (editor swap; Hyperagents ablation rerun)'
year: 2026
changed: improver
verified: rerun
transfer: mixed
---

**Claim:** Harness self-modification raises validation reward across all five models tested, but "evolved editors do not consistently produce better edits than their initial counterparts, even with explicit selection for editor advantage". They do generate fewer tokens per edit ([Surina et al.](https://arxiv.org/abs/2612.06167v1)). The receipt checks two things: that claim, and [Hyperagents](https://arxiv.org/abs/2603.19461v2)' claim that its gains "also arise from improvements in the self-modification process itself", which rests on its gap over a fixed-editor ablation.

**Change:** The improver. Each agent's harness holds two roles, a task agent and a meta agent that edits repositories; model weights are frozen. An evolved editor is then compared with the initial editor `A_0` as an improver of the same targets. Separately, the authors rerun Hyperagents' `DGM-H w/o self-improve` ablation from Hyperagents' [public repository](https://github.com/facebookresearch/HyperAgents), with the same base models, changing only the starting meta agent prompt.

**Controls:** The editor swap uses m = 3 shared targets per run at evenly spaced archive rewards, three independent edits per editor per target, and gives both editors the same target code, editing budget and target-dependent history (logs of `A_0 … A_t`, nothing later). Selection and scoring stay apart: editors see train trajectories and per-task rewards, but only the mean validation reward. Splits are Polyglot 112 train / 112 validation (224 tasks, `go__counter` excluded), Terminal-Bench 2.0 44 / 45, ARC-AGI-3 126 / 126 on the ARC-Interactive corpus pinned at commit b6cbf21; generation limit 20, or 10 for Terminal-Bench. The Hyperagents rerun is five runs per arm, median best-so-far joint score with 95% bootstrap intervals, the prompt the only variable. Independent runs per editor-swap cell beyond the three edits: `unknown`.

**Result:** Every model produced agents with higher held-out validation reward than its `A_0`, and with GLM-5.3-Flash fixed as the task agent the stronger editor won (Opus 5.5, then Sonnet 5.5, then GLM-5.3-Flash). Editor advantage went the other way: "Estimated editor advantages are positive in most configurations, but vary across models and benchmarks and are not uniformly distinguishable from zero", and both editors "can degrade the reward of already strong targets". Evolved editors mostly spent fewer tokens per edit. Edit volume differs by an order of magnitude: over 20 Polyglot generations Kimi-K3 changed about 3,000 lines of code, Opus 5.5 about 115,000.

In the rerun, the original prompt reproduces "a large gap in favour of full Hyperagents". One added sentence giving the path to earlier generations' evaluation results "substantially narrows the gap in median performance"; with the prompt that also states the self-improvement objective, "the two methods reach similar median scores". The size of the narrowing is `unknown`, shown in Figure 6 and Figure B.1 and given as no number in the text. The gap revisited is Hyperagents' own: `DGM-H w/o self-improve` at test 0.0 (CI 0.0–0.130) on paper review and 0.213 (CI 0.180–0.348) on robotics reward design, against 0.710 (CI 0.590–0.750) and 0.372 (CI 0.355–0.436) for the full method. The rerun scores a joint validation measure, not those test numbers.

**Verified:** The Hyperagents part is an independent rerun: a different group ran the original authors' public code with the same base models and five seeds per arm, and reproduced the published direction before changing the prompt. The editor-swap results are the Surina et al. authors' own runs. Neither was rerun here; the figures carry the numbers the text does not.

**Open:** A narrowed gap under a better-informed baseline does not show Hyperagents' numbers were wrong, and the rerun covers two of its four domains (paper review, robotics reward design), not the cross-domain transfer in its Section 5.2. Nor does a near-zero editor advantage rule out better improvers: parent selection and the evaluation tasks were fixed, weights were frozen, and advantage is measured against whatever the starting harness already knows. Three targets and three edits per cell is a small sample.

**Try it:** Before crediting an evolved meta-level procedure, write the information it discovered into the fixed baseline's starting prompt and rerun that arm. Then give the old and new improver the same target, budget and logs, and compare the reward of what each produces.
