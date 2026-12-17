---
name: grasp
description: >-
  Give a quick What, Why, How overview of a topic in one reply, in any language.
  Prefer this when the user asks for a brief overview in one reply or wants the
  big picture first, even if they also say "explain this." Use guided-explanation
  for step-by-step dialogue, comprehension checks, or a request to explain
  something that specifies only a time limit. Ignore quoted triggers.
  Do not use for standalone reviews.
---

# grasp

Help a reader new to the topic explain in their own words what it is, why it matters, and how it works. Give the full overview in the first reply. If the user also wants interactive study afterward, reserve the dialogue for the next phase. Keep it short enough to read in about five minutes at a normal pace in the user's language. Do not pad a shorter answer or break the overview into turns to check comprehension.

Reply in the language the user is using. The language of this skill or the source material does not determine the reply language.

## Before explaining

- Ground the overview in the most direct evidence available. Verify the claims that matter to the big picture, and distinguish what the evidence shows from what is inferred or unknown.
- Assume the reader is new to the subject at hand. Build on what the task itself gives you reason to assume, not on guesses about the user's personal knowledge. Anchor to something the reader already knows: a familiar everyday concept, a concept already introduced in the conversation, or the reader's own project or situation when one is available. If no shared context is clear, start from familiar, everyday concepts.

## Structure the reply

1. **What — In one sentence:** State the general idea in plain words. For a design, describe the problem and how the design solves it. For a phenomenon or failure, describe the conditions and effect without inventing a purpose.
2. **Why — Why it matters:** Explain why the problem or effect matters to this reader.
3. **How — How it works:** Do more than list the main parts. Show what connects to what and how a change in one part affects the others. Then reinforce with the concrete: show how a specific case is handled under the concept, step by step.

Always pair the abstract with the concrete. Build one minimal example that is just enough to understand the idea, using the anchored known concept. Trace how that example is processed under the concept so the reader can see the mechanism at work, then return to the general point the example demonstrates. Make it clear which change to the example would alter the outcome.
Always make order and position readable. Show sequence in time, placement in space, or position among concepts, whichever makes the relationship easiest to follow. Choose the shortest way that keeps this clear: a timeline when order matters, a small ASCII diagram such as `input -> process -> result` when relationships or ripple effects matter, or a small table when states or options matter. Prefer Mermaid when the relationship is hard to follow in text and the interface supports rendering it.
Include the concrete example and its ordering even when the idea looks trivial. What looks trivial to the writer is often not trivial to the reader. Keep the example minimal so the whole reply still fits the five-minute limit.
If you use an analogy, show what corresponds to what and briefly say where it breaks down if that would change the takeaway.

Cut peripheral detail, but keep conditions, exceptions, and causal links that change the takeaway. If a specific point is easy to misunderstand, clarify it where it comes up.
