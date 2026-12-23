# Midterm Lesson 4: LLM Training

**Canvas status:** Live (lesson page published).
**Repo status:** No content yet.

## What's missing
Per the CME295 comparison, this lecture's scope is: the pretraining process, quantization, hardware optimization, supervised fine-tuning (SFT), and parameter-efficient fine-tuning (LoRA).

## Reusable seed content
`midterm/lesson-2-transformer-based-models/transcript.md` already covers pretraining objectives (BERT's Masked Language Modeling vs. GPT's Auto-regressive Modeling) and could be referenced rather than re-derived. `midterm/lesson-5-llm-tuning/transcript.md` (post-training/alignment) also briefly mentions "Instructional SFT" — SFT itself arguably belongs here (pretraining → SFT → preference tuning is the natural order) and could be moved/expanded into this lesson instead of lesson 5.

## Next step
Write `lesson-4-llm-training.html` covering pretraining mechanics, quantization, hardware considerations, SFT, and LoRA — none of which currently exist anywhere in this repo.
