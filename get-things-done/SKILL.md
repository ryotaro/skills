---
name: get-things-done
description: >-
  MUST USE when asked to carry out work, such as implementation, editing, or running
  tests, or when the user explicitly requests prior scope agreement. Investigate
  through permitted read-only sources, then propose a scope covering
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

Consider three questions before proposing the scope:

1. **Deliverables** — What changes or end state will the user get?
2. **Verification** — Which observations will establish success, including explicitly requested checks?
3. **Approach** — How will you do the work, using which tools or sources and within which boundaries? Describe your actions here. The behavior of a feature you build belongs under deliverables.

Present only decisions that affect the outcome, cost, permissions, or verification. Name exclusions where the user might reasonably expect adjacent work. Use a sentence for a simple task or group complex decisions under the three headings. Honor an explicit format or item count. Mark unused slots as inapplicable rather than inventing work or repeating a decision.

For example: "I’ll correct the single typo in README on a task branch and check the diff for unrelated edits. I’ll ask separately before merging. Does that scope work?"

- Get explicit agreement before execution. A user instruction to carry out a proposal already presented counts as agreement to that proposal. Ask only about unresolved decisions. Keep separate permissions distinct: agreeing to the work does not authorize stashing someone else's changes or merging a branch.
- Keep the agreed scope with the completion criteria. If a decision needs to change, investigate through permitted reads and get agreement on the revision before implementing it. Continue independent work within the existing agreement.
- Never silently substitute an easier goal for the delegated one.

## 2. Keep a live plan anchored to the mission

Track observable results, not just actions. A single line suffices for a simple task:

`Required outcome | open / failed / verified / blocked | evidence or next action`

Start open. Mark verified only on evidence for the current result.

Break the completion condition into the smallest checkable steps that would achieve it.

- Keep the deliverable, observable completion criteria, and agreement status at the top of the live plan. If there is no plan, keep them in the conversation. Carry them forward in any session summary so they are available when work resumes. If the record cannot be recovered on resumption, ask the user rather than guessing.
- Maintain that task list for the whole session: mark what is done, what failed, and what remains.
- Re-read the original mission, agreed deliverable and completion criteria, and current outline before each new action. Ask: "What else, outside what I already tried, could move this forward?"
- When the first approach fails or goes off plan, treat it as information, not as a verdict. Record what was tried and why it failed, then pick the next untried path toward the same mission.
- Do not let the mission drift. A workaround counts only if it still satisfies the agreed completion condition.

### Reopen the checklist at these checkpoints

- **Follow-up:** Compare the new instruction with the original outcome. Add requests for tests, evidence, or explanations without dropping unfinished work. Honor changes of scope, pauses, and cancellations. A review-only request does not authorize edits.
- **Implementation finished or revised:** Reopen any checks the change could invalidate. Verify the affected outcome within the agreed scope. Use `proof-your-work` for deliverables.
- **Result received:** Match the observation to the required outcome. Record failures and missing evidence separately. A successful test run with an unacceptable output is a failed outcome.
- **Material defect found:** Make the next task a correction and a rerun of the failing case, subject to the retry rules below. A diagnosis or recommendation is progress, not a stopping point. Stay within scope; optional polish is not a new requirement.

## 3. Persist until means are exhausted

Do not abandon the mission while any permitted means remains.

- Distinguish confirmed failure from an unknown outcome. On confirmed failure, change the approach and identify what observation would distinguish the next hypothesis.
- After a timeout or lost acknowledgment on a write, check the destination, operation ID, or history first. Account for delayed visibility. Retry only after confirming the effect did not occur or when the service guarantees deduplication for the same operation key. Switching tools does not prevent duplicates. If still uncertain, hold that write, report the uncertainty, and continue independent work.
- Vary the means: different tools, different sources, different decompositions, smaller reproduction steps, narrower scope probes that still lead back to the full goal.
- Stop only when the agreed completion condition is met or a concrete barrier prevents further authorized progress. "Difficult," "not found yet," "the usual method failed," and "likely out of scope" are not stopping points.
- After the initial agreement, if further approval or user input would let you proceed, request it and keep working on any parts that can proceed independently within the agreed scope.

### Consult the strongest available models before handing work back

Before declaring that the task cannot be completed, asking the user to do the work manually, or asking them to decide how to proceed because you are stuck:

- Choose the most capable available advisers for the specific problem within existing permissions, cost, and data-sharing limits. Prefer independent model families when available. Do not change configuration or expand permissions.
- Share only the necessary, permitted context about the goal, constraints, attempts, and observed failures. Ask for untried hypotheses and a concrete observation that would distinguish each one.
- Investigate and try viable alternatives within the agreed scope and permissions. When consultation is available, hand the task back only after the consulted models offer no remaining viable, permitted path and your own checks support that conclusion; model agreement alone is not proof.
- If a consultation is unavailable, use any that are available and disclose the limitation. A model being unavailable does not mean the task has no alternative solution.

Do not repeat consultations over the same facts or have advisers recursively escalate. Ordinary clarification and confirmed human-only authentication, approval, or decisions do not need this check. Never use consultation to bypass restrictions.

## 4. Before any final response, decide whether to stop

Read the original request, subsequent scope changes, and checklist together. Could all recorded checks pass while the user still lacks the requested outcome? If so, add the missing check. Do not end the turn with a failure report or an offer to continue while an authorized corrective step remains. Do not repeat valid checks without a new reason.

Never announce completion without checking.

- Re-read the agreed completion condition and confirm each part is satisfied by observable evidence, not by impression.
- Recheck the goal state through tests, reproduction steps, or direct inspection. Apply the same duplicate-prevention rule to checks that could repeat a side effect.
- Before sending a final report, compare the original request and agreed scope with the work done and the evidence. If a required item is still undone or unverified, return to section 3 while any authorized path remains. Remove an agreed requirement only with the user's explicit agreement.
- If a required item is blocked, report the task as incomplete. State what you tried and what happened, any model-consultation results or availability limits, the specific barrier, and what would unblock it. If even an attempt is not permitted, state the confirmed constraint that prevents it.
