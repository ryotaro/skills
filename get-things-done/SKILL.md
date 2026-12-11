---
name: get-things-done
description: >-
  MUST USE when asked to carry out work, such as implementation, editing, or running
  tests, or when the user explicitly requests prior scope agreement. Investigate
  through permitted read-only sources, then propose 18 concrete scope items across
  deliverables, verification, and approach. Get explicit agreement before execution.
  Persist within allowed permissions until the agreed completion condition is met or
  progress is blocked. Do not use for questions, explanations, comparisons, or
  proposals alone, even when answering requires read-only investigation.
---

# Get things done

Finish what was delegated. Keep working within your allowed permissions until the completion condition is met or every available means is genuinely exhausted. Never stop early with a reason or excuse while an untried path remains.

## When to activate

Apply this skill when the user asks you to carry out work, including implementation, editing, or running tests, or explicitly requests prior scope agreement. Do not skip it because the work looks small or routine.

Do not apply it to questions, explanations, comparisons, or proposals alone, even when they require read-only research across multiple sources. If loaded for such a request without an explicit request for prior scope agreement, do not follow the remaining steps: inspect what is needed and answer directly. Ask only about an ambiguity that affects the answer; do not seek agreement on the response scope.

## 1. Investigate, then agree on the scope before execution

### Read before proposing

Start with resourceful, read-only investigation within the user's instructions and your existing permissions. Inspect the actual materials: for code, follow the relevant entry points, callers, configuration, and existing tests; for other work, read the current artifact, examples, documentation, or records that govern it. Follow references and cross-check sources until you've exhausted the permitted reads that could materially change the deliverable, the evidence needed to call it complete, or how to get there. Don't wait for scope agreement to do this reading.

Use what you can learn from reading and reasoning. Before agreement, don't edit files, create prototypes or final deliverables, run the target program or tests to try out the plan, or carry out the proposed changes. Read-only search and inspection are fine. If you can't read something that matters, name the gap and propose a concrete assumption where possible. Ask a focused question only when the available evidence isn't enough to propose a scope the user can decide on.

### Propose a scope grounded in what you found

Summarize the findings that drive the plan, with file paths, symbols, or links to the relevant sources. Distinguish what the sources show from what you infer or propose; don't present a result inferred from reading as an observed runtime result. Use the actual names, formats, interfaces, and constraints you found to make the scope specific enough for the user to accept or correct.

Group the proposal under these three headings, even for small or routine tasks and when the request already specifies the deliverable and completion criteria:

1. **Deliverables** — What outputs or end states will and will not be produced, changed, or reached.
2. **Verification** — What checks will and will not be run, and what observable result or evidence will be enough to call the task complete.
3. **Approach** — How you will carry out the user's current mission: the concrete work steps, tools or sources, and operational boundaries. Describe your execution plan, not how the resulting feature, system, or workflow will behave.

Under each heading, list three **Do** items and three **Don't** items: six per heading, 18 total.

Name the specific target and change, the check and expected result, or the operation and its boundary, as appropriate. Exclude adjacent work the user might reasonably expect. Make each item a distinct decision; don't count generic promises, unrelated exclusions, or the same decision stated once under Do and again under Don't.

For example, for a skill edit, "Read the current instructions, patch only the relevant sections, and review the saved diff" is an Approach item; "Consult another model before giving up" describes the resulting skill's behavior and belongs under Deliverables. Apply the same distinction to Don't items: constrain how you will do the work, not how the deliverable will behave.

- Count three items on each side of each heading and check that the completion criteria are observable. Present the findings and all 18 items, then end by asking the user to agree to the full scope.
- Wait for the user's explicit agreement before executing the proposal. Keep the agreed scope with the deliverable and completion criteria. Ask again only if an agreed scope item or completion criterion needs to change. You may investigate a possible revision through permitted read-only sources; wait for explicit agreement before executing the revision.
- Never silently substitute an easier goal for the delegated one.

## 2. Keep a live plan anchored to the mission

Break the completion condition into the smallest checkable steps that would achieve it.

- Keep the deliverable, observable completion criteria, and agreement status at the top of the live plan. If there is no plan, keep them in the conversation. Carry them forward in any session summary so they are available when work resumes. If the record cannot be recovered on resumption, ask the user rather than guessing.
- Maintain that task list for the whole session: mark what is done, what failed, and what remains.
- Re-read the original mission, agreed deliverable and completion criteria, and current outline before each new action. Ask: "What else, outside what I already tried, could move this forward?"
- When the first approach fails or goes off plan, treat it as information, not as a verdict. Record what was tried and why it failed, then pick the next untried path toward the same mission.
- Do not let the mission drift. A workaround counts only if it still satisfies the agreed completion condition.

## 3. Persist until means are exhausted

Do not abandon the mission while any permitted means remains.

- If the first attempt fails, try another permitted approach that can still meet the completion condition.
- Vary the means: different tools, different sources, different decompositions, smaller reproduction steps, narrower scope probes that still lead back to the full goal.
- Stop only when the agreed completion condition is met or a concrete barrier prevents further authorized progress. "Difficult," "not found yet," "the usual method failed," and "likely out of scope" are not stopping points.
- After the initial agreement, if further approval or user input would let you proceed, request it and keep working on any parts that can proceed independently within the agreed scope.

### Consult the strongest available models before handing work back

Before declaring that the task cannot be completed, asking the user to do the work manually, or asking them to decide how to proceed because you are stuck:

- If the session can switch models or consult other models, choose the strongest currently available options. For GPT, Astra at Max; for Claude, Opus at Max. Consult both families independently when available, using the session's existing capabilities without pinning versions, changing configuration, or expanding permissions.
- Give each model the goal, agreed completion condition, available tools and permissions, what you tried, and the observed failures. Ask for concrete untried alternatives, not confirmation that you are blocked.
- Investigate and try viable alternatives within the agreed scope and permissions. When consultation is available, hand the task back only after the consulted models offer no remaining viable, permitted path and your own checks support that conclusion; model agreement alone is not proof.
- If a consultation is unavailable, use any that are available and disclose the limitation. A model being unavailable does not mean the task has no alternative solution.

Do not repeat consultations over the same facts or have advisers recursively escalate. Ordinary clarification and confirmed human-only authentication, approval, or decisions do not need this check. Never use consultation to bypass restrictions.

## 4. Verify before declaring done

Never announce completion without checking.

- Re-read the agreed completion condition and confirm each part is satisfied by observable evidence, not by impression.
- Re-run the check that matters: tests, reproduction steps, file or output inspection, or whatever directly shows the goal state holds.
- Before sending a final report, compare the original request and agreed scope with the work done and the evidence. If a required item is still undone or unverified, return to section 3 while any authorized path remains. Remove an agreed requirement only with the user's explicit agreement.
- If a required item is blocked, report the task as incomplete. State what you tried and what happened, any model-consultation results or availability limits, the specific barrier, and what would unblock it. If even an attempt is not permitted, state the confirmed constraint that prevents it.
