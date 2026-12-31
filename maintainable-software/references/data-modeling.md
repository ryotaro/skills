# Make data contracts explicit

Read a signature and follow its types. Can you identify every input and output field, nested element, allowed state, constraint and absence rule without tracing the implementation? If any answer depends on finding a string key in a caller, revise the contract.

## Choose by meaning

| What the keys represent | Representation |
| --- | --- |
| Known attributes of one thing | A record, structure, data class or typed dictionary with declared fields |
| Values discovered at runtime | A map with explicit key and value types, such as `Map<CustomerId, Customer>` |
| A choice between states | Tagged alternatives carrying only the fields valid in that state |
| An opaque payload | Keep it at the boundary with a documented reason and a narrow owner |

Apply this recursively to functions, methods, module boundaries and collection elements. Give parameters and returns explicit types. Use named results for multiple meanings; reserve positional pairs for obvious conventions.

```text
Avoid: collect(Map<Text, Any>) -> (Flag, List<Any>)

Use:   collect(Request) -> Result
       Request = { account: Account, items: List<Item> }
       Account = { id: AccountId, alias?: Text }
       Item = { quantity: PositiveCount, price: Money }
       Result = Success(List<Receipt>) | Failure(Reason)
```

Define the referenced types and their constraints. Distinguish missing from present-but-empty and nullable. Model incompatible states as alternatives. Use distinct types or validated constructors for easily confused identifiers, amounts, units and durations when they prevent actual errors.

## Validate once at the trust boundary

Treat files, configuration, process output, service responses and user input as unknown until checked. Validate shape, required fields, ranges and cross-field rules before constructing trusted values. Report the failing location safely. Never substitute a cast, unrestricted object, catch-all type or unchecked assertion for validation.

Keep one authoritative definition per contract. Derive checks from it or verify that runtime validation and static types agree. Reuse the validated external shape internally when semantics match. Convert at the boundary when they differ. Keep independent contracts separate even if fields currently coincide.
