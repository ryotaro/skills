# Decide whether the work is complete

Review the final state against the original request. Inspect the complete change since work began, including committed attempts, configuration, dependencies, tests, documentation and new files. Account for any user edits separately.

## Review as a new maintainer

- Trace each requirement and affected caller to an observed result. Check for regressions, security risks, partial failure and recovery.
- Explain why each change remains. Remove abandoned experiments, dead code, unused dependencies, debug output and placeholders. Can a simpler design preserve the same guarantees? Would a single rule change require duplicate edits?
- Check cohesion, dependency direction, predictable effects and reversibility. Follow types alone through nested parameters and results. Check runtime validation at trust boundaries.
- Ignore tests and their imports. Would each new production symbol, visibility change or setting still be needed? Trace tested logic from a real entry point, including registrations and callbacks, or cite the required external contract. If only tests use an addition, move test support into the suite or remove the duplicate and retarget its tests to the real path. Preserve the assertions and rerun the affected tests and user path before PASS.
- Identify the defect each added test catches. Check mutation evidence for critical rules, tier omissions and untested risks. Inspect exclusions, suppressions and configuration changes for weakened safeguards. Never lower strictness to pass. Keep legitimate exceptions narrow and evidenced.
- Follow the setup and operating instructions without conversation history. Check changed commands, examples and design explanations. After corrections repeat affected checks and review the final diff again.
- For each new program, locate its manifest, typed source, strict checker configuration and combined check command. Run that command and confirm it checks the actual files. Missing project infrastructure is a failed requirement even if sample output is correct.

## Independent review

For major architectural changes, authentication, authorization, monetary operations, deletion or migration, obtain a fresh review by default. Recommend one for complex domain rules; ordinary features may use one and minor edits usually need only self-review. Follow delegation and data-sharing permissions. Give the reviewer requirements, relevant context, full diff, standards and raw results without the implementer's verdict. Resolve findings and verify corrections. Disclose unavailable review and any residual risk; do not claim it happened.

## Report evidence

Run the ordinary combined checks on the final state, including applicable build, static analysis, strict types, formatting, unit, integration and end-to-end tests. Exercise the normal user path and inspect the actual output. Report live verification separately. For each check distinguish passed, failed, unrun and inapplicable. Give concise commands, observed evidence and reasons for gaps.

| Decision | Condition |
| --- | --- |
| PASS | All required checks for the agreed scope passed and the requested effect was observed. |
| FAIL | A requirement or check failed, including unresolved baseline failures without agreed deferral. |
| BLOCKED | A specific external constraint prevents required implementation, repair or verification. |

Continue on actionable failures. If blocked, name the constraint, failed checks, remaining work and what would unblock it. Report explicitly deferred issues even when the reduced scope passes. Never describe the whole suite as green while failures remain.
