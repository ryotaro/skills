---
name: proof-your-work
description: Use **whenever** you create or change a deliverable, including software, documents, and settings. Before reporting completion, verify the intended outcome where it matters and give the reader direct access to the result and its evidence.
---

# Proof your work

**Verify each outcome the user asked for.** For each one, name what you expect to observe and ask: “Could I still see this if that feature were broken?” If yes, choose a check that distinguishes success from failure. One end-to-end run can cover several outcomes if it produces evidence for each. For a typo, reading the corrected sentence on the published page may be enough.

**Observe the outcome where it matters.** Use the environment and perspective the request calls for. Capture what you actually see there: a screenshot, a request and its response, a log excerpt, or another record that shows the result.

- **Software:** Run the relevant unit tests, then exercise the changed behavior as a caller or user. For a save feature, change a value in the running app, save it, reopen the record, and capture the value that persisted.
- **Documents:** Reopen the document from its intended destination as a reader. For a published table, check the page, section, and rendered columns; capture the table as displayed.
- **Settings:** Trigger the behavior the setting controls. For notification routing, send an authorized test notification and capture its arrival at the intended destination. Reading back the configured address proves only that the address was saved.

**Choose inputs that make the result meaningful.** Exercise the normal path with a representative input whose expected result you know in advance. When a condition should change the outcome, vary just that condition and check the difference.

**Keep going while verification is possible.** If the outcome is wrong, correct it and check again. If one method fails, try another permitted way to observe the same outcome. If approval would let you proceed, request it and resume when granted. Only a concrete barrier, such as missing access or a policy restriction, warrants a blocked report. State what you tried, what remains unverified, and what would unblock it. Do not call the work complete.

**Make the report understandable at a glance and auditable claim by claim.** Say what changed, where you checked it, and what you observed. For each material claim, include both:

- **Artifact:** A direct URL or file path to the result the reader would want to inspect.
- **Evidence:** A verbatim excerpt of the check's actual output, or an attachment or direct link to the captured screenshot or log. A paraphrase of the result or a link to the deliverable alone is not evidence of the check.

Before reporting completion, compare the evidence with the original request, outcome by outcome. If any outcome lacks evidence, verify it or explicitly mark it as unverified and explain the blocker. Can the reader understand the result without opening anything and go straight to the evidence for any claim they want to check?
