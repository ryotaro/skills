---
name: maintainable-software
description: Use before creating or changing code, including small scripts, scheduled jobs, auxiliary programs, tests, fixes and refactors. Deliver software another maintainer can set up, understand, change and verify without the original conversation.
---

# Maintainable software

Deliver the required quality with the least necessary complexity. Assume someone else, human or agent, will make the next change.

## Read before deciding

Read every matching guide before that phase. Recheck the table when the task changes or resumes. New projects require the first four guides.

| When | Guide |
| --- | --- |
| Adding features, restructuring or choosing dependencies | [Design and project setup](references/design.md) |
| Defining, passing or changing structured data | [Data contracts](references/data-modeling.md) |
| Adding or changing behavior, fixing bugs or working on tests | [Testing](references/testing.md) |
| Handling configuration, external systems, storage or failure | [Reliability and security](references/reliability.md) |
| Investigating bugs, failed checks or abandoned attempts | [Debugging](references/debugging.md) |
| Before declaring any change complete | [Review and completion](references/review.md) |

## Scope and decision rules

MUST and MUST NOT are mandatory. SHOULD requires a concrete reason to depart. MAY permits a choice. Treat direct instructions as mandatory unless qualified.

Apply the same standard to retained helpers and small programs. Scale down the structure. A user may explicitly request a throwaway artifact; agree which maintenance requirements can be omitted. Exempt an agent's own probe only when safe, temporary, solely investigative, never delivered, never retained and never scheduled. Reassess before saving or reusing it. Always protect data and verify results.

Follow explicit project and language rules, including stricter checks. Investigate apparent conflicts and ask about unresolved trade-offs. Existing shortcuts do not establish policy. Apply these requirements even when no specialized guidance exists.

## Before writing a retained program

Classify each deliverable by its intended use. A recurring job needs a project even when developed in a temporary workspace. An adjacent legacy project does not dictate a new project's language.

**Set up the project before writing the first feature.** Where the requested runtime has both a plain scripting language and a statically typed source variant, use the typed variant for new source unless explicit constraints rule it out. Comments on untyped source alone cannot satisfy this requirement.

1. Create or reuse a package manifest even with zero runtime dependencies. Declare the runtime, development tools, entry point and repeatable operations.
2. Enable strict static checking of source and tests. Wire it into the single check command along with analysis, format checks and applicable test tiers. Demonstrate that a temporary type mismatch fails the check, then remove it.
3. Define independently runnable unit, integration and end-to-end test commands for applicable tiers. Include all three in the combined check for a command that computes and stores results. Test the rule, the real storage boundary and the executable through its public arguments. A manual run cannot replace a repeatable end-to-end test. Reuse fixtures and keep each tier focused on its own risk.
4. Verify a clean setup. If tools are missing, try permitted local or declared project dependencies. If still blocked, identify the missing prerequisite and report BLOCKED. Never silently fall back to a loose script.

## Production code integrity

Never add production code or widen access solely for tests. Keep test helpers in test code. Test the implementation reached by real callers. Every new production helper must serve a runtime path or an explicitly required external contract, even if all tests were removed.

## Work in verified increments

1. **Start from the intended outcome.** Define an observable acceptance check. Trace the entry point, callers, affected dependencies, similar implementations, types, tests and conventions. Establish the starting check results and protect existing work. Resolve facts locally. Make reversible low-impact choices; confirm ambiguous business rules and obtain authorization before irreversible operations.
2. **Design for maintenance.** Decide responsibilities, inputs, outputs, side effects, failure modes, reuse and test boundaries before implementation. Provide a reproducible project with declared dependencies, strict typing where available, runnable tests and one ordinary check command. A standalone untyped script is insufficient for a retained tool.
3. **Apply YAGNI, KISS, then DRY.** After correctness, safety and required quality, ask what is necessary now, how simply it can work, then which knowledge needs a single definition. Separate independent responsibilities. Every abstraction, setting, dependency, test and document must earn its place.
4. **Make data contracts explicit.** Signatures and referenced types must reveal the entire nested structure. Never pass a record across a function boundary as an untyped dictionary.
5. **Prove behavior.** Identify the defect each test detects. Run it red for the intended reason, make the smallest working change, simplify and rerun. Use applicable unit, integration and end-to-end checks. Challenge important tests with realistic faults. Remove redundant additions. Verify each increment and earlier guarantees before continuing.
6. **Resolve causes.** Isolate each experiment. Remove rejected changes before the next attempt. Retain only changes you would make knowing the cause from the outset. Reproduce the original success with that final set alone.
7. **Improve what you touch.** Investigate existing failures. Never use them to excuse another failure or lower a standard. Separate independent repairs; agree any deferral with the user.
8. **Finish on evidence.** Review the entire change and rerun checks on the final state. Never weaken checks or silently waive requirements for size, time, context limits or convenience. Report PASS only with evidence; otherwise report FAIL or BLOCKED and the outstanding work.
