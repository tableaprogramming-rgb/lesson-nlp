# Context Handoff: NLP Class — TF-IDF Exercise (SIH 2026 Dataset)

Paste this whole file into a new Claude conversation to pick up where this one left off.

## The goal

I'm teaching an NLP class. The first exercise for my students is to learn TF-IDF and apply it to a real dataset. I want help designing what exactly they should look for / do with TF-IDF on this data — the pedagogical angle, not just the math.

## The dataset

**Source:** Kaggle dataset `riteshmaurya86/sih-2026-problem-statements-dataset` — official problem statements for the Smart India Hackathon (SIH) 2026.

**Location:** Downloaded and unzipped on my Mac at:
`/Users/ericmagto/Projects/lesson-nlp/activities/problem_statements_dataset/archive/`

Contents of that folder:
- `SIH_2026_Problem_Statements.csv` (and matching `.xlsx`)
- `README.md` (dataset documentation)
- `ps_by_category.png`, `ps_by_organization.png`, `ps_by_theme.png` (pre-made summary charts)

**Structure:** 226 rows (problem statements), columns are:
`S.No., Organization, Problem Statement Title, Category, PS Number, Submitted Idea(s) Count, Theme, Deadline for Idea Submission`

**Key stats already pulled from the data:**
- Title length: min 2 words, max 60 words, average ~12.1 words per title — short documents, real text.
- Category: 2 classes, imbalanced — Software 172, Hardware 54.
- Theme: 18 unique values. Top themes: Miscellaneous (38), Smart Automation (31), Disaster Management (29), Blockchain & Cybersecurity (22), MedTech/BioTech/HealthTech (14).
- Organization: 30 unique values. Top orgs: AICTE (34), Ministry of Earth Sciences/MoES (30), NTRO (23), ISRO (11), Ministry of Home Affairs (11).
- Titles are buzzword-heavy — document frequency of common terms across the 226 titles: "AI" 29.6%, "system" 22.1%, "based" 18.1%, "platform" 11.1%, "development" 9.3%, "smart" 8.0%, "monitoring" 6.6%, "management" 6.2%, "digital" 6.2%.

## Ideas already brainstormed for the exercise

Sequenced roughly from "best first demo" to "richer extension":

1. **The buzzword problem (recommended opener).** Compute plain word frequency (raw TF) across all 226 titles — "AI," "system," "based," "smart" dominate. Then compute TF-IDF and show those same words get crushed toward zero while specific, distinguishing terms rise to the top. Directly demonstrates *why* IDF matters, using the buzzword stats above as concrete before/after evidence.

2. **Build a mini search engine (recommended hands-on deliverable).** Vectorize all 226 titles with TF-IDF, let students type free-text queries ("flood early warning," "elderly healthcare," "cybersecurity for banking"), and rank statements by cosine similarity. Tangible, demo-able live in class.

3. **Reverse-engineer the Theme label.** Concatenate titles per theme into 18 "super-documents," run TF-IDF across those, pull each theme's top distinguishing keywords, then have students guess the theme from the keyword list alone. Interesting edge case: "Miscellaneous" (38 statements) is a grab-bag with likely no coherent vocabulary — good discussion point.

4. **Organization "fingerprints."** Same approach as #3 but grouped by organization (30 orgs). Compare specialized agencies (ISRO, Earth Sciences) — likely distinctive vocabulary — against orgs that blend into generic buzzword soup.

5. **Find near-duplicate / templated problem statements.** Pairwise cosine similarity across all 226 TF-IDF vectors to surface near-duplicate titles — government hackathon statements are often templated (e.g., "AI-Based X for North Eastern Region" with a swapped noun), so real templated pairs are likely to surface. Good "detective" exercise.

6. **Predict Category from title text (stretch goal).** Only 2 classes (Software 172 / Hardware 54). Feed TF-IDF vectors into a simple classifier (logistic regression / Naive Bayes). Must discuss the imbalance — always guessing "Software" already gets ~76% accuracy, so that's the baseline to beat.

**Recommended sequencing given so far:** #1 → #2 as the core flagship exercise (conceptual reveal, then hands-on build), with #3–#5 as "if time permits" extensions or follow-up homework, and #6 as an optional stretch goal for more advanced students.

## Where we left off / open next step

I had offered to turn one of these into an actual student-facing exercise handout — with starter code, the dataset already wired in, and a few reflection questions. That hasn't been done yet. A good next step for a new session is to ask me which idea(s) to build into that handout, then produce it (probably as a Jupyter notebook or a markdown handout with embedded code cells, given this is a hands-on coding exercise for students).

## Practical notes for the new session

- The `problem_statements_dataset` folder (and its `archive` subfolder) may or may not be connected in the new session — check before assuming file access, and ask the user to reconnect/attach if needed.
- The Kaggle API was tried first for downloading this dataset but was blocked by organizational network egress policy in both the cloud sandbox and the local device VM; the dataset was ultimately downloaded manually by the user through their browser. No API key or credential needs to carry over — the user was advised to revoke that Kaggle token after use.
