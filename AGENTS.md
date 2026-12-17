# Skill design rules

Write each skill for a recurring task. Start with the outcome someone needs and the decisions that lead to it. A reader facing the same task in a different setting should be able to use the instructions without rewriting them.

## Define when the skill applies

- Give the skill a name that describes the task. Place its instructions in `<skill-name>/SKILL.md` and include `name` and `description` in the front matter.
- Describe the user's intent and the conditions that make the skill useful. If two skills cover similar ground, identify the choice that distinguishes them, such as whether the reader needs a quick answer or an ongoing dialogue.

## Keep the method portable

- **Keep proper names out of skills.** Do not use product, application, vendor, organization, project, or person names in skill names, descriptions, instructions, or examples. Refer to the role or capability the task requires, such as “the reviewer” or “the shared document.”
- Treat details that vary by assignment as inputs. Use the audience, destination, tools, and constraints supplied for the current task rather than embedding those from a previous one.
- Preserve details that change a decision. State what to inspect, when to act, and what result counts as complete. For example, “reopen the saved document at the requested destination and check that the revised passage is present” gives a usable check without prescribing an application or a sequence of clicks.

## Review for reuse

Before adding or revising a skill, try its instructions against two plausible situations that use different tools or involve different people. Can a reader tell when to start, what to do, and how to recognize success in both? If a step works in only one situation, identify the underlying requirement and rewrite the step around it. Keep any condition that affects the outcome.
