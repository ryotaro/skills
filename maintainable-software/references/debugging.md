# Keep only the repair

Ask: **Knowing the cause from the start, would I still make every change in this diff?** Preserve evidence of failed experiments separately from the delivered behavior.

## Establish what changed

Record starting files, in-progress work and baseline results for build, type checks, analysis and tests. Prioritize affected checks when expensive. Reproduce failures on the starting revision under matching conditions before calling them pre-existing. Keep unknown origin explicit.

When continuing someone else's investigation, distinguish their unrelated changes from experiments explicitly identified as part of the repair. Confirm ownership before undoing ambiguous edits. Protect unrelated work throughout.

## Isolate each hypothesis

1. Reproduce the symptom through the original entry point. Capture expected and observed results and isolate a failing regression check.
2. Name one suspected cause and predict an observation that would distinguish it. Use inspection or an isolated, reversible change. Track the exact edits and result for each attempt.
3. When evidence rejects a hypothesis, **remove its edits before the next attempt**. Verify the starting state for that experiment. Keep a combination only while explicitly testing an interaction. Never revert an entire file over someone else's changes.
4. Once the cause is established, inspect the cumulative change from the original baseline, including earlier attempts. Remove experiments, diagnostics, speculative guards, dependencies, configuration, mistaken tests and obsolete comments. If necessity is uncertain, omit the change in isolation and rerun the reproduction.
5. Verify the minimal repair alone, then repeat the original user path and affected checks. Treat an independently discovered improvement as a separate change with its own evidence and authorization.

Example: two attempts increased the timeout and added retries. A conversion fix finally corrected the output. Restore the original timeout and retry policy, keep the conversion correction and regression test, and prove the output is still correct.

Avoid speculative exceptions, forced casts, fixed sleeps, special cases, arbitrary retry increases and disabled checks. Explain any authorized temporary workaround, remaining risk and removal condition.

## Handle existing failures

An existing failure explains timing. It grants no waiver.

- Fix introduced failures and address existing defects in the touched area. Trace related failures far enough to establish impact.
- For a small unrelated defect, isolate the repair and verify separately within authorization. Seek approval before expanding scope. For substantial unrelated work, explain cause, impact and options and agree on a plan.
- Attempt safe environment repairs. Report specific missing access or prerequisites if blocked. Apply the same discipline to type errors, analysis, build failures and design debt.
- Require explicit user agreement for deferral. Keep the failure visible and distinguish the agreed scope from overall project health.
