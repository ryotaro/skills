# Make failures safe and diagnosable

Trace the operation from input to durable effect. For each boundary ask what happens if it fails before, during or just after a write. Apply safeguards to plausible risks and test recovery in isolation.

## Configuration and trust

- Validate required settings before effects begin. Use documented safe defaults. Externalize environment-specific values and name business constants. Add configuration only for actual variation.
- Keep credentials out of source, examples, history and diagnostics. Request minimum permissions, limit data collection and retention, and protect private data in transit and storage.
- Validate untrusted values before use. Keep data separate from executable instructions. Constrain paths and destinations to the authorized scope. Fail closed on access decisions.

## Failure and recovery

- Distinguish bad input, unavailable dependencies and broken invariants. Preserve causes and useful context up to the layer able to respond. Return actionable, sanitized failures and a detectable failure status. Never silently turn an error into an empty successful result.
- Bound waits. Retry only transient failures with a limit and an appropriate delay when repeating is safe. Release resources on every exit path.
- Consider repeated calls, overlapping jobs, interruption, exhausted storage and lost acknowledgments. Select atomic replacement, transactions, deduplication, exclusion or explicit recovery as needed. If a remote write may have succeeded, reconcile the outcome before retrying.
- For example, when replacing a report, finish and validate a temporary copy before publishing. Simulate a failed write and confirm the previous report remains usable. When creation alone is authorized, prevent replacement even under concurrent runs.

## Operational evidence

Give operators enough information to identify the run, time, affected scope, progress, completed effects, failure stage, cause and safe next action. Choose status, summary, logs and run records appropriate to the workload. Avoid excessive output, sensitive payloads and internal details in public errors. Verify what the caller actually receives on both success and failure.
