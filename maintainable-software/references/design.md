# Design for the next change

Before coding, sketch the path from the caller to the observable result. Identify where each rule lives, what can fail, and which parts a maintainer must read to change one rule. Record decisions in proportion to risk. A small local change rarely needs a separate design document.

## Establish a reproducible project

- Reuse existing project infrastructure. For a new tool, declare the runtime, versions, development and runtime dependencies, and reproducible resolution in the ecosystem's project manifest and lock mechanism where supported. Choose a strictly checked language variant over its untyped counterpart by default. For dynamic languages use annotations and strict static checking. Prefer a general-purpose language when command orchestration grows into domain logic.
- Provide conventional locations for source, tests and configuration. Make setup, build where applicable, start, test, lint, type checking and formatting discoverable. Provide one command that runs all ordinary checks, including format verification without rewriting files. Reuse conventional commands instead of redundant wrappers.
- For new projects and dependency changes, verify setup and checks in a clean environment. Use only declared prerequisites and documented steps. Look for undeclared global tools, cached results, machine paths and manually created directories. Report any limitation.

## Choose the simplest boundaries

Keep the entry point responsible for wiring. Separate external reads and writes from decisions so rules can run offline. For example, pass parsed entries to a deduplication function; let the caller open the source and save the result. Functions in one file may suffice.

- Give each component one coherent reason to change. Keep dependencies acyclic and infrastructure details local. Introduce a narrow contract controlled by the consumer when this isolates a real dependency. Keep implementations substitutable, including failure behavior. Provide extension points for demonstrated variation.
- Require a present reason for every interface, factory, base class, injection mechanism or utility. Prefer explicit arguments. Keep state ownership visible; avoid mutable globals, import-time effects, implicit working directories, hidden environment reads and call-order dependencies. Make time and randomness controllable.
- Make effects predictable from names and signatures. A lookup that mutates state needs a clearer contract. Prefer easy-to-reverse decisions when alternatives otherwise meet requirements.
- Share rules that must change together. Equal formulas for independent fees can evolve separately. Reconsider cohesion above 50 lines per function, 300 per file, three levels of nesting or five parameters. Split only when understanding or testing improves.
- Improve the area touched. Isolate unrelated cleanup and propose broader migrations separately.

## Evaluate cost

Look first for existing code, standard facilities and installed dependencies. Before adding a dependency, check maintenance, trust, compatibility, known risks and ongoing cost. Prefer a small local solution for trivial work and a mature implementation for complex correctness-sensitive work.

Estimate frequency and input size. Bound memory, repeated work and concurrency. Measure suspected bottlenecks under representative load before optimizing.

## Leave a usable handoff

In the project overview or linked documentation cover purpose, constraints, prerequisites, setup, configuration, run and verification commands, and where responsibilities live. Test the instructions. Update related examples and remove obsolete guidance when behavior changes.

Use comments for invariants, constraints and surprising decisions. Clarify names and structure before explaining mechanics. For costly or hard-to-reverse decisions record context, alternatives, choice, reason and consequences. Link to authoritative definitions for details that change.
