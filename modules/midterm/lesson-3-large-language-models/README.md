# Midterm Lesson 3: Large Language Models

**Canvas status:** Live (lesson page published), hands-on assignment published.
**Repo status:** No lecture HTML/transcript yet — the lesson is currently delivered entirely through the hands-on assignment below.

## What this lesson currently is
The hands-on content for this lesson lives in `assignments/05-llm-gpt2-spreadsheet/`:
- `INSTRUCTIONS.html` — the GPT-2-in-a-spreadsheet exercise (tokenization through next-token prediction)
- `DEFENSE.html` — oral defense schedule and rubric

## What's missing
A standalone lecture page introducing "what is a Large Language Model" at a conceptual level — scale, generation vs. understanding, context length — before students dive into the spreadsheet mechanics. Per the CME295 comparison, this lecture's scope should include: LLM definitions, Mixture of Experts (MoE), context length, temperature/sampling strategies (the assignment currently only does greedy argmax), prompting, in-context learning, chain-of-thought, and self-consistency.

## Next step
Write `lesson-3-large-language-models.html` (Canvas-compatible inline-style format, matching `midterm/lesson-1-transformer-architecture` once built) covering the gap above, then link forward to the existing spreadsheet assignment as the hands-on component.
