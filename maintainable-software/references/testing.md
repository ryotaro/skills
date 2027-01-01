# Keep tests that detect meaningful faults

Before adding a case, name the violated requirement, a plausible fault and the observable failure. Derive expected results independently of the implementation. After adding it, ask what protection or explanation would disappear if it were removed.

## Select cases and tiers

Partition equivalent inputs and exercise meaningful boundaries. For free delivery from 3000 inclusive, 2999 and 3000 expose a threshold error; three amounts far above it miss the distinction. Include another case only for a distinct risk, such as a higher threshold or a previous regression.

Consider normal use, invalid, missing, empty and extreme inputs, external outages, timeout, repeats, partial failure, recovery and historical bugs. Use decision tables for interacting conditions and state transitions for sequences. Avoid exhaustive combinations without distinct consequences.

Place each risk at the cheapest tier that can reveal it. Evaluate all three ordinary tiers; implement each applicable tier and explain omissions in terms of absent or already covered risks.

| Tier | Evidence | Run |
| --- | --- | --- |
| Unit | Rules, boundaries and transitions in isolation | During each increment |
| Integration | Components exchange real data correctly across a boundary | With units on feature completion |
| End-to-end | Normal entry point through final visible effect, including exit status and persisted content | With all ordinary checks before handoff |
| Live | Actual external compatibility in an authorized environment | Separately when required |

Support individual tier runs and one combined ordinary run without external credentials. Keep live checks opt-in. Use real internal code, temporary storage and isolated databases where feasible. Substitute at costly, unsafe or unavailable boundaries, such as a local service double. State what remains unverified. Control clocks and randomness.

## Test the production path

Start at the real entry point and trace the rule to the implementation the test exercises. Keep fixtures, builders and test adapters in the test suite. Never add a parallel calculation, alias, class, method, branch, setting or public interface solely to give tests a target. Prefer testing private behavior through its caller.

For example, if a report calculates a fee inline, test the report or extract the rule and make the report call it. Remove the inline copy. A unit test that catches a mutation in a separate fee helper says nothing about the report.

Extracting pure logic and isolating external dependencies are useful when production uses those boundaries. For a contract intended for external consumers, exercise the published interface as a consumer would. Exporting a symbol alone does not establish a contract.

## Demonstrate detection

1. Write the behavioral test first. For a bug, reproduce the original symptom. Ensure the check reaches the target and fails on the intended assertion. Resolve setup failures first.
2. Implement the smallest fix. Run green, refactor and rerun. Keep cases independent, deterministic, order-insensitive and diagnostic. A behavior-preserving refactor should keep them green.
3. **Mutation checks are required** for amounts, aggregation, authorization, deletion or overwrite guards, critical rules, complex branches and state transitions. Usually apply them to bug fixes too. Use judgment for transformations; simple plumbing and declarations rarely need them.
4. In isolation, introduce one plausible fault per critical decision, such as changing `>=` to `>`, reversing a guard or omitting an update. Run the relevant tests and identify the intended failure. Restore the precise original, verify the diff and rerun green. Manual changes suffice. Never exercise destructive variants against real data.
5. For a surviving mutation, determine whether observable requirements differ. Add a test for a real gap, clarify ambiguous behavior or document equivalence. A perfect mutation score is unnecessary.

## Prune and protect

One mutation can fail many redundant cases. Merge or remove new duplicates; retain distinct guarantees, integration risks and meaningful regression examples. Do not delete existing tests without authorization. Keep setup and failure messages as maintainable as production code.

Reject tautologies, checking a mock's own return, copied implementation formulas, bare execution, unchecked snapshots, and tests of language primitives. Test presence, accessors and call order only when explicitly contractual. Never skip, loosen, change expectations to match output, hide errors, exclude measurements or add test-only production branches to force success. Cite the changed requirement or proven test error for legitimate corrections.

Aim for branch coverage of at least 90% on critical logic and 80% on general logic. Evaluate declarations, configuration and generated code separately. Report gaps and risk, including unavailable measurements. Prioritize defect detection, regression protection, readability and minimal duplication over targets. Never add cases just to increase a metric.
