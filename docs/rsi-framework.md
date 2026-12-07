# A benchmark-centered map of recursive self-improvement

[简体中文](../README.zh-CN.md#rsi-framework) · [繁體中文](../README.zh-TW.md#rsi-framework) · [Evidence ledger](../README.md#receipts)

**A seed benchmark tells an agent where to start. The harder problem is noticing what it misses and closing that gap without grading your own homework.**

## The loop from first principles

When a system fails on something the evaluator does not measure, the optimizer has no reason to fix it. Adding a regression test turns an observed failure into a signal the next iteration can use. But if the proposer can also choose the acceptance test or change the scoring rule, a higher score no longer tells us which changed: the system, the exam, or both.

1. **Seed.** Define the system being improved, an initial benchmark, a budget and constraints. Declare what can change: prompts, data, code, weights or the improver. Record the baseline and keep the acceptance service and its permissions separate.
2. **Observe.** Collect traces, misses, regressions and uncertainty. Record missing scores as missing, not zero. Use representative development data that the editor is allowed to see.
3. **Expand.** Let the agent propose new tests, edge cases, fixtures, training data or benchmark slices. Check their provenance, expected results and novelty. For a bug test, show it fails for the intended reason on the old system and passes on a valid fix; use independent variants to check that it is not tailored to one solution. New tests first belong to development, not independent evidence.
4. **Change.** Propose one attributable change and evaluate it in a resettable sandbox. Keep the iteration budget and the production permissions explicit; a test-only change is not proof of a system improvement.
5. **Verify and retain.** Compare old and new on the same protected tasks, load and hardware where applicable. Report quality and resource trade-offs, critical regressions, and a matched-budget baseline. Keep the revision, test diffs and results as a receipt; retain a rollback path. If repeated accept/reject feedback can reveal the held-out set, rotate it and reserve a fresh final slice for reporting.
6. **Repeat.** On fresh failure families, test whether the improved system can produce better *next* iterations. Freeze the improver in a matched-budget control. Count the discovery and evaluation costs, not just execution costs after selection.

| Claim | What you need to see |
| --- | --- |
| **Optimization on a fixed benchmark** | The system or artifact scores higher on the supplied benchmark. Test-time retries on one task are not durable self-improvement. |
| **Durable self-improvement** | An agent creates a reusable change to its own system and the gain holds on fresh tasks. Automating edits to a separate artifact is useful, but does not show the agent itself improved. |
| **Agent-grown evaluation** | The agent finds genuinely missed failures and adds useful coverage or data. Track how many proposed cases survive independent checks and which uncovered failures are now detected. This is a separate axis, not proof of recursion. |
| **Recursive self-improvement** | An updated improver produces better subsequent improvements on fresh rounds than a frozen improver under the same budget. Merely letting it edit itself, or observing rising scores after more attempts, is not enough. |

Humans may supply the initial tasks, safety constraints and acceptance authority. Track later human interventions explicitly: who found the failure, wrote the case, repaired the system and approved promotion? **Autonomous discovery does not require giving the agent control of the final judge.**

## Domains and starter benchmarks

A starter benchmark is an instrument, not a complete definition of success. The entry in the fourth column is an example of coverage an agent could propose, not a result demonstrated by that benchmark.

| Domain | What the agent can change | Seed benchmark or measurement | What the agent could add | Independent check |
| --- | --- | --- | --- | --- |
| **Model and data iteration** | Training examples, sampling/filtering, training recipes, weight updates | [PostTrainBench](https://arxiv.org/abs/2603.08640v2) for budgeted post-training experiments | Ambiguous examples, data-quality checks, underrepresented input families | Fresh task families, capability retention, deduplication against evaluation data and fixed training budget |
| **Online maintenance and reliability** | Triage policy, runbooks, recovery workflows | [Microsoft AIOpsLab](https://github.com/microsoft/AIOpsLab) as a simulated incident environment | New combinations of service failures, partial recovery and retry cases | Hidden incident replays; recovery time, service health and collateral impact. No production deployment implied. |
| **Serving performance and infrastructure** | Router, batching, cache policy, kernels | [KernelBench](https://github.com/ScalingIntelligence/KernelBench) for kernels; for serving, replay a fixed request trace with declared hardware and load | Mixed lengths, burst load, cache pressure and eviction races | Output parity, tail latency, throughput and memory at the same quality and load; a kernel speedup is not a serving speedup. |
| **Inference-time prompts and harnesses** | Prompts, tools, memory, retries and graders in development | [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) for terminal tasks or a held-out task suite; [GEPA](https://github.com/gepa-ai/gepa) is an optimizer, not a benchmark | Tool timeouts, misleading observations, long context and ambiguous instructions | Unseen task families or model swaps, and an unchanged harness with equally many attempts or tokens. |

## Starter kit: articles, papers and runnable components

These are first-party sources or project entry points. Inclusion does not mean we ran the code or that the system demonstrates recursive improvement.

| Starting point | Why read it | Where the evidence stops |
| --- | --- | --- |
| [OpenAI: a trace-to-eval improvement loop](https://developers.openai.com/cookbook/examples/agents_sdk/agent_improvement_loop) | Worked path from traces to a regression test and a reviewed fix. | Synthetic example, not independent evidence of recursive gains. |
| [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Design multi-step evals and measure actual outcomes rather than claimed success. | Eval methods, not a self-improving system. |
| [Google DeepMind: AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [receipt](../receipts/alphaevolve.md) | Study program search when the proposed artifact can be checked. | Strong artifacts in specified domains do not show the improver itself got better. |
| [Sakana AI: DGM](https://sakana.ai/dgm/) · [repository](https://github.com/jennyzzt/dgm) · [receipt](../receipts/darwin-godel-machine.md) | See a lineage of agent variants that rewrite their own code. | Benchmark subset and transfer results matter; agent code evolution is not proof of autonomous benchmark discovery. |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) | Reference implementation for evolving programs around a supplied evaluator. | Search machinery, not an independent acceptance gate or proof of compounding gains. |
| [GEPA](https://github.com/gepa-ai/gepa) · [paper](https://arxiv.org/abs/2507.19457v2) | See how failure feedback can drive prompt and artifact changes. | Gains depend on tasks and evaluator; does not establish improver-level recursion. |
| [SEAL](https://github.com/Continual-Intelligence/SEAL) · [receipt](../receipts/seal.md) | See a model generate update data and directives for itself. | Self-generated training data and weight updates are not self-authored validation. |
| [STOP](../receipts/stop.md) and [Flex-RSI](../receipts/flex-rsi.md) | Compare two approaches to making the improver editable. | Inspect model dependence, matched-budget controls and whether the improver was isolated. |

## Worked design: a cache-aware router

This is a synthetic experiment design, not a benchmark run or claim about a particular implementation.

- **Seed:** a router test checks that a prefix routes to the worker with its cache. Freeze baseline, trace and evaluation rules.
- **Discover:** a replay trace shows a worker evicted a prefix but the router missed that notification. The agent proposes a regression: the router receives events 41 and 43, recovers 42, then a direct index lookup must no longer report that worker for that prefix. Another worker still holding the same prefix must remain in the index.
- **Improve:** verify the new case catches the old behavior. Apply and test the recovery change. This only establishes that the specific failure was addressed.
- **Verify independently:** run fresh event mixes and cache-pressure traces under the same budget. Check index and output correctness as well as tail latency and extra remote calls. Do not tune on this final set.
- **Test recursion separately:** on new classes of traces, compare the updated discovery-and-fix workflow to the original one. Measure accepted fixes per unit of budget and unintended regressions, not just number of generated tests.

For one fixed before/after evaluation, see [make a receipt](your-first-receipt.md). For the broader paper and tool directory, see [Sources](../README.md#sources).
