# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an **NLP & Deep Learning course curriculum** project designed for undergraduate students (18-24 years old), covering NLP from mathematical foundations through modern transformer-based LLMs.

**Term**: Dates below (Sep 4, Sep 22, Oct 2 assignment due-dates observed on the live Canvas course) indicate the actual current term runs roughly Aug–Dec 2026, not the Jan–May 2026 range previously assumed here — treat the exact term boundaries as unconfirmed until verified against Canvas/the registrar.

### Project Structure — matches the live Canvas course, not a generic 11-module plan

`modules/` is organized by **exam period** (Prelim / Pre-Midterm / Midterm / Finals), with lesson numbers matching Canvas exactly, because the course that's actually being taught is a leaner, re-sequenced version of the originally-planned 11-module curriculum (see `COURSE_OUTLINE.md`, which is now partially stale — it still describes the old plan).

```
modules/
├── prelim/                              # Canvas group: "Prelim: Classical NLP"
│   ├── lesson-00-math-foundations/
│   ├── lesson-01-intro-nlp/
│   ├── lesson-02-topic-modeling/
│   └── lesson-03-sentiment-classification/
├── pre-midterm/                          # Canvas group: "Pre-Midterm"
│   └── lesson-0.1-word-vectors/
├── midterm/                              # Canvas group: "Midterm: Artificial Neural Network and Large Language Models"
│   ├── lesson-1-transformer-architecture/
│   ├── lesson-2-transformer-based-models/
│   ├── lesson-3-large-language-models/
│   ├── lesson-4-llm-training/
│   └── lesson-5-llm-tuning/
├── finals/                               # Canvas group: "Finals: LLM Agents and Evaluation"
│   ├── lesson-6-llm-reasoning/
│   ├── lesson-7-agentic-llm/
│   ├── lesson-8-llm-evaluation/
│   └── lesson-9-current-trends/
└── self-study/                           # NOT on Canvas this term — optional background reading only
    ├── rnns-grus/
    └── dependency-parsing/
```

Each lesson folder follows this pattern (not every lesson has every piece — see status table below):
```
lesson-N-topic/
├── <topic>.html or index.html    # Interactive presentation slides, where built
├── transcript.md                  # Transcript/study guide for students
├── README.md                      # Present only on not-yet-built lessons: scope notes + Canvas status
└── code/                          # Python/PyTorch implementation examples, where applicable
```

**Current Status**:

| Canvas group | Lesson | Folder | Status |
|---|---|---|---|
| Prelim: Classical NLP | Lesson 00: Math Foundations | `prelim/lesson-00-math-foundations` | ✅ Complete |
| | Lesson 01: What is NLP? | `prelim/lesson-01-intro-nlp` | ✅ Complete |
| | Lesson 02: Topic Modeling | `prelim/lesson-02-topic-modeling` | ✅ Complete |
| | Lesson 03: Sentiment Classification | `prelim/lesson-03-sentiment-classification` | ✅ Complete |
| | Activity 1: Problem Statement Exploration | `activities/activity_1/` | ✅ Complete (Canvas assignment) |
| Pre-Midterm | Lesson 0.1: Word Vectors & PyTorch Fundamentals | `pre-midterm/lesson-0.1-word-vectors` | ✅ Complete |
| | Assignment 0.1: Iris Dataset in Excel | `assignments/04-artificial-neural-networks/` | ✅ Complete (Canvas assignment) |
| Midterm | Lesson 1: Transformer Architecture | `midterm/lesson-1-transformer-architecture` | ⚠️ Transcript only, no HTML slides |
| | Lesson 2: Transformer Based Models | `midterm/lesson-2-transformer-based-models` | ⚠️ Transcript only, no HTML slides |
| | Lesson 3: Large Language Models | `midterm/lesson-3-large-language-models` | ❌ Not built (README notes scope) |
| | Assignment: LLM in a Spreadsheet (+ Defense) | `assignments/05-llm-gpt2-spreadsheet/` | ✅ Complete (Canvas assignment) |
| | Assignment: Teaching DistilGPT2 Cebuano (+ Defense) — covers Lessons 2–5 | `assignments/06-cebuano-llm-adaptation/` | ✅ Complete (Canvas assignment) |
| | Lesson 4: LLM Training | `midterm/lesson-4-llm-training` | ❌ Not built (README notes scope) |
| | Lesson 5: LLM Tuning | `midterm/lesson-5-llm-tuning` | ⚠️ Transcript only, no HTML slides |
| Finals | Lesson 6: LLM Reasoning | `finals/lesson-6-llm-reasoning` | ❌ Not built (README notes scope) |
| | Lesson 7: Agentic LLM | `finals/lesson-7-agentic-llm` | ⚠️ Transcript only, no HTML slides |
| | Lesson 8: LLM Evaluation | `finals/lesson-8-llm-evaluation` | ❌ Not built (README notes scope) |
| | Lesson 9: Current Trends | `finals/lesson-9-current-trends` | ❌ Not built (README notes scope) |
| Self-study (optional) | RNNs & GRUs | `self-study/rnns-grus` | ⚠️ Transcript only; not required this term |
| | Dependency Parsing | `self-study/dependency-parsing` | ⚠️ Transcript only; not required this term |

## Key Architecture & Patterns

### Pedagogical Framework

The curriculum follows these principles (see `PEDAGOGY_AND_STYLE.md`):

1. **The Metaphor Method**: Complex concepts explained via real-world analogies
2. **Scaffolding**: High-level context → Historical background → Technical implementation
3. **Modular Learning**: Students navigate modules from a central hub (index.html) to prevent information overload
4. **Visual Reinforcement**: Icons, diagrams, and structured grids break up text

### Front-End Architecture

**Two distinct HTML styles are in use, by design** — pick based on where the lesson lives:

1. **Glassmorphism slide-deck** (`prelim/lesson-00` through `lesson-03`): the original hub-navigated presentation format.
   - Dark mode, `#0f0f1a` background, Indigo→Purple→Pink gradients, `Inter`/`Fira Code` fonts
   - Depends on `assets/style.css` + `assets/script.js` (slide-based keyboard nav, Arrow keys/spacebar)
   - Use this style **only** for content that stays a standalone browser page — it will NOT survive being pasted into Canvas (Canvas strips `<link>`/`<script>` tags).
2. **Canvas-safe inline-style page** (`pre-midterm/lesson-0.1` onward): single scrollable `<div>`, every style inline, no external CSS/JS.
   - Purple/blue/yellow palette (`#563d7c` headers, `#0056b3` callouts, `#ffc107` key-idea boxes) matching `assignments/04` and `assignments/05`
   - Use this style for **any lesson actually delivered via Canvas** — it's copy-pasteable directly into Canvas's rich content editor and still opens standalone from the hub.
- **Responsive Design**: CSS Flexbox/Grid, mobile-first approach

### Content Organization

**Components per lesson** (not all lessons have all of these — see status table above):
1. **HTML Presentation**: Interactive slides or a Canvas-safe page (see Front-End Architecture above for which style to use)
2. **Markdown Transcript** (`transcript.md`): Study guide with the same content in text form
3. **README.md** (not-yet-built lessons only): scope notes, Canvas publish status, and what content is still needed
4. **Code Examples** (`code/*.py`): Working Python/PyTorch implementations demonstrating concepts

### Tone & Voice

- **Encouraging & Accessible**: Precise technical details but welcoming to beginners
- **Empowering**: Each section concludes with "you can do this" sentiment + actionable next steps
- **Context-First**: Explain *why* something exists before explaining *how* to use it

## Common Development Tasks

### Running Python Code Examples

Each lesson's code examples are standalone Python scripts designed to be executed directly:

```bash
python modules/prelim/lesson-00-math-foundations/code/matrices.py
python modules/prelim/lesson-01-intro-nlp/code/intro.py
python modules/prelim/lesson-02-topic-modeling/code/topic_modeling.py
python modules/prelim/lesson-03-sentiment-classification/code/sentiment.py
python modules/pre-midterm/lesson-0.1-word-vectors/code/01_tensors.py
```

No dependencies required for basic examples. More advanced modules may require:
- `numpy` - Matrix operations
- `scikit-learn` - Machine learning algorithms
- `nltk` - Natural language toolkit

Install with: `pip install numpy scikit-learn nltk torch`

### Viewing Course Materials Locally

Open `index.html` in a web browser to navigate all modules. Each module HTML file can be opened directly in a browser—no server required.

### Building Out a Not-Yet-Built Lesson (e.g., Lesson 3, 4, 6, 8, or 9)

These already have a `README.md` placeholder under `modules/<period>/lesson-N-topic/` noting scope and reusable seed content. To build one out:

1. **Create the HTML presentation**: `lesson-N-topic.html`, using the **Canvas-safe inline-style format** (see Front-End Architecture) — these lessons are delivered via Canvas, so the glassmorphism slide-deck format will not survive that trip.
2. **Create transcript**: `transcript.md` — mirror the HTML content in Markdown, include code snippets/diagrams as ASCII/Mermaid.
3. **Create code examples** (if applicable): `code/*.py` — simple, runnable, well-commented.
4. **Delete the `README.md` placeholder** once real content replaces it.
5. **Update `index.html`**: change that lesson's card from "View Notes" (pointing at the README) to "View Lesson" (pointing at the new HTML file).
6. **Update the status table in this file** (`CLAUDE.md`) to reflect the new status.

## File Structure & Key Files

- **index.html** - Main entry point, grouped by Canvas exam period (Prelim/Pre-Midterm/Midterm/Finals/Self-Study)
- **modules/** - Lesson content, organized by exam period (see Project Structure above)
- **assignments/** - Graded Canvas assignments (e.g. `04-artificial-neural-networks`, `05-llm-gpt2-spreadsheet`), using the Canvas-safe inline-style HTML format
- **activities/** - Smaller in-class/Canvas activities (e.g. `activity_1`), same inline-style format
- **COURSE_OUTLINE.md** - Original semester calendar and pacing strategy — **partially stale**, describes the pre-restructure 11-module plan rather than the live Canvas sequence in `modules/`
- **PEDAGOGY_AND_STYLE.md** - Design system, tone, and architectural decisions
- **assets/style.css** - Shared styles for the glassmorphism slide-deck format (prelim lessons only)
- **assets/script.js** - Slide navigation (keyboard controls, hiding/showing slides) for the glassmorphism format

## Important Notes for Contributors

1. **No Build Process**: This is a static site. CSS and JS are inline or linked directly—no bundling needed.
2. **Semantic HTML**: Use proper semantic tags (`<section>`, `<header>`, `<nav>`, `<footer>`) to model web standards for students.
3. **Mobile-First**: All designs should work on mobile before desktop optimization.
4. **Accessibility**: Ensure keyboard navigation works (especially arrow key support, for the glassmorphism slide format). Test with screen readers.
5. **Code Quality in Examples**: Keep Python examples simple, well-commented, and educational. Avoid production patterns that would confuse learners.
6. **Consistency**: Match the HTML style appropriate to the lesson's location (see Front-End Architecture) — don't mix glassmorphism slides into a Canvas-delivered lesson or vice versa.

## Known Limitations & Future Work

- Midterm Lessons 1, 2, 5 and Finals Lesson 7 have transcripts but no HTML slides yet
- Midterm Lessons 3, 4 and Finals Lessons 6, 8, 9 have no content yet at all (only a `README.md` scope note each — see status table above)
- `COURSE_OUTLINE.md` describes the old 11-module/14-week plan and needs a rewrite to match the live Canvas structure (Prelim → Pre-Midterm → Midterm → Finals) once the Finals timeline is confirmed
- RNN/GRU and Dependency Parsing (`modules/self-study/`) are intentionally not part of this term's taught material — demoted to optional reading since Canvas has no lesson entries for them
- No quiz/assessment system yet (QTI-compatible quizzes are planned per course outline)
- No interactive code execution environment (students run code locally)
- Limited accessibility testing (should audit semantic HTML and ARIA labels)
