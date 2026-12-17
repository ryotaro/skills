---
name: proof-your-work
description: Use whenever you create or change a deliverable or report a research finding. Choose the verification target before starting, observe the result where the user relies on it, and provide direct evidence before reporting completion.
---

# Proof your work

**Start with the primary capability.** Use the mission checklist from `ehho-ehho` when available. For each outcome, record the expected observation before testing, then the actual observation and evidence. Installation, syntax, discovery, and a successful exit can all pass while the user's task fails.

**Work backward from the user's goal.** Before choosing checks, list what must be true for the work to count as complete, including any checks the user explicitly requested. For each inferred condition, ask: “If this were false, could the goal still be met?” If so, it is not required. Then test the list as a whole: “Could every condition hold and the user still not get what they asked for?” Look for a concrete counterexample and add the missing condition it reveals.

**Set the verification target before editing.** For each behavioral outcome, put one line in the scope or checklist: `entry point and environment | representative input | observable pass condition | target tier`. Choose the highest tier that adds evidence about the requested outcome within the agreed scope. If the outcome requires a higher tier than you can run, keep that target open. Ask before crossing the agreed boundary, including changes to shared systems, messages to other people, or charges, even from a personal device.

| Tier | What the check actually exercises |
| --- | --- |
| T1 | The idea or text: try an expression in a REPL, inspect a diff, or lint a file. Changed behavior has not been exercised. |
| T2 | The changed component: run its implementation in a unit test, without starting the app. |
| T3 | The running app and relevant dependencies: load the new config and observe which backend handles a request. |
| T4 | The full user path in a local or isolated test environment, from the normal entry point to the observable result. |
| T5 | The full user path in the actual operating environment. This can be the user's own device. |

Run relevant unit and integration checks as you work toward the target; add a separate check when it catches a failure the others would miss. Classify by the path covered: an API request can be end-to-end for an API consumer, but it bypasses the Save button in a UI task.

For example, if asked to fix an integration and put proof of connectivity in a pull request, distinguish four facts: the changed code behaves as expected, it reaches the intended service, the observed run used the revision under review, and its evidence is visible in the requested pull request. A passing mock test and the right commit hash in the pull request can coexist with a broken connection.

**Choose a check for each required condition.** Name what you expect to observe and ask: “Could I still see this if the condition were false?” If yes, choose a check that distinguishes success from failure. One end-to-end run can cover several conditions if it produces evidence for each. For a typo, reading the corrected sentence on the published page may be enough.

**Link observations to the same attempt.** When records could be confused, match the relevant target, environment, revision, and operation across the evidence. For example, a receipt for notification n16 cannot establish delivery of n17, even if both were sent to the same address seconds apart. A mismatch leaves delivery unverified. It does not prove failure. Use identifiers when available or another distinguishing observation.

**Observe the outcome where it matters.** Use the environment and perspective the request calls for. Before a check that could send, charge, or change state, inspect existing records first. If the outcome is uncertain, reconcile it or establish that a repeat cannot duplicate the effect before retrying. Capture what you actually see there: a screenshot, a request and its response, a log excerpt, or another record that shows the result.

- **Software:** Run the relevant unit tests, then exercise the changed behavior as a caller or user. For a save feature, change a value in the running app, save it, reopen the record, and capture the value that persisted.
- **Documents:** Reopen the document from its intended destination as a reader. For a published table, check the page, section, and rendered columns; capture the table as displayed.
- **Research:** Match the evidence to the claim. For “what does this version specify?”, cite the relevant passage in the versioned primary source. For “is this setting effective on my device?”, use the source to predict the result, then trigger the behavior on that device and compare. A documented default does not establish the active behavior.
- **Settings:** Trigger the behavior the setting controls. For notification routing, confirm arrival at the intended destination. If a fresh test is needed and authorized, send a distinguishable test notification and match the receipt. Reading back the configured address proves only that the address was saved.
- **Skills, prompts, and templates:** Exercise the installed revision in a fresh, permitted context without the author's conversation or intended answer. Confirm which revision ran. Capture the actual input, invocation, and output. An author-written illustration is not execution evidence. If independent execution is unavailable, identify the limitation and narrow the claim.
  For a ChatGPT plugin skill, use the ChatGPT session the user authorized (via CDP if that's the agreed entry point). Give the same task in a fresh chat on each revision. If the skill should perform a check, capture the action and its result; a promise to run it or a test for wording does not count.

**Check the check (red, then green).** For a bug fix, a new behavioral check, or a result that could pass for the wrong reason:

1. **Before editing:** Run the representative case at the target entry point on the original revision. Record the actual result. If the defect does not reproduce, say so. To test whether the check can detect the defect, inject it only in a disposable copy or controlled fixture; label this as a negative control, not an observed failure of the original.
2. **Inspect the failure:** Confirm the check rejected the specific defect. A setup error does not count. If the broken case passes, strengthen the check before trusting it.
3. **Green:** Fix the defect or remove the injected fault. Rerun the same check with the same acceptance criteria on the intended revision. Record both observations. Keep injected faults out of the deliverable.

If a negative control is unsafe, disproportionate, or outside scope, use the strongest permitted direct observation instead. Do not claim a red run you did not observe.

**Choose inputs that make the result meaningful.** Exercise the normal path with a representative input whose expected result you know in advance. When a condition should change the outcome, vary just that condition and check the difference.

**For qualitative work, define what good looks like before the run.** Derive observable criteria from the user's references and constraints. Include what must stay unchanged. Compare the output to those criteria and distinguish observed differences from judgments that still need the user's assessment.

**After each result, update the checklist before reporting.**

- **Pass:** Link the observation to the outcome it actually demonstrates.
- **Confirmed defect:** Mark the outcome failed. For authorized implementation work, correct the cause and rerun the same case on the revised artifact. Recheck other outcomes affected by the change.
- **Inconclusive:** Keep the outcome open. Try a different permitted observation. If genuinely blocked, identify what could not be verified, why, and what would unblock it.

**Before reporting, compare the evidence with the original goal again.** Only observations of the current revision count for affected outcomes. Never present a predicted, reconstructed, or hand-written result as observed output. If a required check remains open or failed and a permitted corrective step is available, take it before ending the turn.

**Make the report understandable at a glance and auditable claim by claim.** Say what changed, where you checked it, and what you observed. Keep the verification report separate from copy intended for a third party unless the user asks to include it there. If the user asks for copy only, do the checks and return only the copy. When reporting verification, include both for each material claim:

- **Artifact:** A direct URL or file path to the result the reader would want to inspect.
- **Evidence:** A verbatim excerpt of the check's actual output, or an attachment or direct link to the captured screenshot or log. A paraphrase of the result or a link to the deliverable alone is not evidence of the check.

**Report completion only when every required condition has evidence.** For behavioral changes, report the target tier, the tier actually verified, and the before/after observations at the target entry point. If only T2 passed and the required T4 run is blocked, report what T2 proved, what remains unverified, and what would unblock T4. Do not lower the target to match the tests that passed. Follow the stopping rule in `ehho-ehho` for any open condition.
