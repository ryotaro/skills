---
name: proof-your-work
description: Use **whenever** you create or change a deliverable, including software, documents, and settings. Before reporting completion, verify the intended outcome where it matters and give the reader direct access to the result and its evidence.
---

# Proof your work

**Work backward from the user's goal.** Before choosing checks, list what must be true for the work to count as complete, including any checks the user explicitly requested. For each inferred condition, ask: “If this were false, could the goal still be met?” If so, it is not required. Then test the list as a whole: “Could every condition hold and the user still not get what they asked for?” Look for a concrete counterexample and add the missing condition it reveals.

For example, if asked to fix an integration and put proof of connectivity in a pull request, distinguish four facts: the changed code behaves as expected, it reaches the intended service, the observed run used the revision under review, and its evidence is visible in the requested pull request. A passing mock test and the right commit hash in the pull request can coexist with a broken connection.

**Choose a check for each required condition.** Name what you expect to observe and ask: “Could I still see this if the condition were false?” If yes, choose a check that distinguishes success from failure. One end-to-end run can cover several conditions if it produces evidence for each. For a typo, reading the corrected sentence on the published page may be enough.

**Link observations to the same attempt.** When records could be confused, match the relevant target, environment, revision, and operation across the evidence. For example, a receipt for notification n16 cannot establish delivery of n17, even if both were sent to the same address seconds apart. A mismatch leaves delivery unverified. It does not prove failure. Use identifiers when available or another distinguishing observation.

**Observe the outcome where it matters.** Use the environment and perspective the request calls for. Before a check that could send, charge, or change state, inspect existing records first. If the outcome is uncertain, reconcile it or establish that a repeat cannot duplicate the effect before retrying. Capture what you actually see there: a screenshot, a request and its response, a log excerpt, or another record that shows the result.

- **Software:** Run the relevant unit tests, then exercise the changed behavior as a caller or user. For a save feature, change a value in the running app, save it, reopen the record, and capture the value that persisted.
- **Documents:** Reopen the document from its intended destination as a reader. For a published table, check the page, section, and rendered columns; capture the table as displayed.
- **Settings:** Trigger the behavior the setting controls. For notification routing, confirm arrival at the intended destination. If a fresh test is needed and authorized, send a distinguishable test notification and match the receipt. Reading back the configured address proves only that the address was saved.

**Choose inputs that make the result meaningful.** Exercise the normal path with a representative input whose expected result you know in advance. When a condition should change the outcome, vary just that condition and check the difference.

**Keep going while verification is possible.** If the outcome is wrong, correct it and check again. If one method fails, try another permitted way to observe the same outcome. If approval would let you proceed, request it and resume when granted. Only a concrete barrier, such as missing access or a policy restriction, warrants a blocked report. State what you tried, what remains unverified, and what would unblock it. Do not call the work complete.

**Make the report understandable at a glance and auditable claim by claim.** Say what changed, where you checked it, and what you observed. Keep the verification report separate from copy intended for a third party unless the user asks to include it there. If the user asks for copy only, do the checks and return only the copy. When reporting verification, include both for each material claim:

- **Artifact:** A direct URL or file path to the result the reader would want to inspect.
- **Evidence:** A verbatim excerpt of the check's actual output, or an attachment or direct link to the captured screenshot or log. A paraphrase of the result or a link to the deliverable alone is not evidence of the check.

**Report completion only when every required condition has evidence.** Return to the list of conditions and show the observation that distinguishes each one from failure. When a required condition depends on a particular environment or user-facing entry point, verify it there. A substitute check counts only if it establishes the same condition. If a required check still lacks evidence, follow the stopping rule in `get-things-done` and limit your claims to what the evidence shows.
