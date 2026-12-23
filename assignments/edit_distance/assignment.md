# Edit Distance & Spell Checking Assignment

## 📖 Overview

In this assignment, you'll **manually calculate edit distance** (also called Levenshtein distance) to understand how spell checkers work. You'll measure how many "edits" are needed to transform a misspelled word into each word in a dictionary, then identify the closest matches.

**Focus:** Understanding *why* spell checkers suggest certain words as corrections, not just *what* they suggest.

---

## 🎯 What is Edit Distance?

Edit distance measures the **minimum number of single-character edits** needed to change one word into another. The allowed edits are:

1. **Insertion** - Add a character: `cat` → `cart`
2. **Deletion** - Remove a character: `cart` → `cat`
3. **Substitution** - Replace a character: `cat` → `bat`

**Example:**
- `kitten` → `sitting` requires 3 edits:
  - `kitten` → `sitten` (substitute k→s)
  - `sitten` → `sittin` (substitute e→i)
  - `sittin` → `sitting` (insert g)
  - **Edit Distance = 3**

---

## 🛠️ How Spell Checkers Use Edit Distance

When you type a word that's not in the dictionary:

1. The spell checker generates all possible words that are **1-2 edits away**
2. It checks if any of those generated words are in the dictionary
3. It suggests the closest matches (lowest edit distance) as corrections

**Example:** You type `"recieve"`
- Edit distance 1: `receive` ✓ (found in dictionary!)
- Edit distance 2: `decieve`, `recieve` variants, etc.
- The spell checker suggests: `receive`

---

## 📝 Your Assignment

### Part 1: Manual Calculation

You will work with **5 misspelled words**, calculating edit distance for each against a dictionary of words. Complete all 5 scenarios.

---

#### **Scenario 1: `"logik"`**

Calculate the **edit distance** from `"logik"` to each of the 24 words below:

**Dictionary Words:**
1. logic
2. login
3. log
4. logs
5. logical
6. lotion
7. loin
8. topic
9. toxic
10. lager
11. blight
12. floppy
13. magik
14. tragic
15. fright
16. organic
17. long
18. link
19. loci
20. loving
21. logia
22. liquid
23. lyric
24. latino

---

#### **Scenario 2: `"algoritm"`**

Calculate the **edit distance** from `"algoritm"` to each of the 20 words below:

**Dictionary Words:**
1. algorithm
2. alternate
3. altitude
4. algebra
5. algae
6. allergic
7. alligator
8. allocate
9. allure
10. alert
11. alien
12. align
13. alive
14. alkali
15. almanac
16. almighty
17. almost
18. almond
19. along
20. aloof

---

#### **Scenario 3: `"inteligence"`**

Calculate the **edit distance** from `"inteligence"` to each of the 20 words below:

**Dictionary Words:**
1. intelligence
2. intelligent
3. intelligible
4. intense
5. intention
6. interact
7. interest
8. interior
9. internal
10. internet
11. interval
12. interview
13. intimate
14. intolerant
15. introduce
16. intuition
17. invade
18. invalid
19. invent
20. invest

---

#### **Scenario 4: `"sintax"`**

Calculate the **edit distance** from `"sintax"` to each of the 18 words below:

**Dictionary Words:**
1. syntax
2. system
3. symptom
4. synonym
5. synopsis
6. synthetic
7. siphon
8. siesta
9. signal
10. signature
11. silence
12. silicon
13. similar
14. simple
15. simulate
16. simultaneous
17. single
18. sinister

---

#### **Scenario 5: `"parsng"`**

Calculate the **edit distance** from `"parsng"` to each of the 18 words below:

**Dictionary Words:**
1. parsing
2. pardon
3. parent
4. parish
5. parity
6. parking
7. parley
8. parrot
9. parse
10. partial
11. particle
12. particular
13. partly
14. partner
15. passage
16. passing
17. passion
18. passive

---

### Part 2: Sort and Analyze

For **each of the 5 scenarios**:

1. **Calculate** the edit distance from the misspelled word to each dictionary word
2. **Record** your calculations (show your work!)
3. **Sort** the words from **lowest to highest** edit distance
4. **Identify** the top 3 candidates that a spell checker would suggest

---

## ✍️ How to Show Your Work

Create a table for your answers:

| Word | Edit Distance | Operations |
|------|---------------|------------|
| logic | ? | [describe the edits] |
| login | ? | [describe the edits] |
| ... | | |

**Example for one word:**
- Word: `"lore"`
- Edit distance from `"logik"`: 3
- Operations: 
  - `logik` → `loge` (delete k)
  - `loge` → `lore` (substitute g→r)
  - Actually 2 operations! Edit distance = 2

---

## 🎯 Grading Rubric

| Criteria | Points |
|----------|--------|
| Correct calculations (all 5 scenarios) | 60 pts |
| Clear documentation of edits (work shown) | 15 pts |
| Correct sorting by edit distance (all 5) | 10 pts |
| Written analysis (see below) | 15 pts |
| **Total** | **100 pts** |

---

## 💭 Written Analysis (8-10 sentences)

After completing all 5 scenarios, answer these questions:

1. **Compare the top suggestions** across all 5 misspellings. Did common words always rank highest?
2. **Which misspelling had the clearest "winner"?** Which was most ambiguous?
3. **Pattern observation:** What types of errors (insertion, deletion, substitution) were most common in the 5 misspellings?
4. **Real-world testing:** Pick 2 misspellings and test them in a real spell checker (Google Docs, Word, etc.). Did it suggest your top candidates?
5. **Why might some misspellings have multiple similarly-close words?** What would a spell checker need to decide between them?
6. **How might frequency/context help?** For example, if someone typed `"logik"` in a code editor, would that change your recommendation vs. in a news article?

---

## 📤 What to Submit

1. **5 Calculation Tables** - One for each scenario with all edit distances and operations
2. **5 Sorted Lists** - Words ranked from lowest to highest edit distance for each scenario
3. **5 Top-3 Recommendations** - Which words would a spell checker suggest for each misspelling?
4. **Written Analysis** - Your 8-10 sentence reflection comparing all scenarios

**Format:** 
- Markdown file (`.md`), Word doc, or PDF
- Name it: `edit_distance_FirstName_LastName`
- Submit via [course platform]

---

## 💡 Pro Tips

1. **Work systematically** - For each word, list every operation step-by-step
2. **Use a table or chart** - Keeps your work organized and easy to check
3. **Double-check edits** - Count carefully; one mistake compounds
4. **Think about patterns** - Words with similar letters usually have lower distances
5. **Compare to spell-check** - Test your top 3 in a real spell checker (Microsoft Word, Google Docs, etc.)

---

## ❓ Common Questions

**Q: Can I use an online calculator?**
A: No - the point is to understand the process manually. But you *can* verify your answers after submission.

**Q: What if two words have the same edit distance?**
A: Good question! Real spell checkers use **word frequency** as a tiebreaker. More common words rank higher.

**Q: Do I need to show *all* possible edit sequences?**
A: No - just show *one optimal path* (the shortest sequence of edits). There may be multiple valid paths with the same distance.

**Q: Why is this important?**
A: Understanding edit distance teaches you how autocorrect, search engines, DNA sequence matching, and plagiarism detection all work under the hood!

---

## 🔗 Resources & References

- **Edit Distance Algorithm:** [Levenshtein Distance - Wikipedia](https://en.wikipedia.org/wiki/Levenshtein_distance)
- **Interactive Tool (for verification only):** [Edit Distance Calculator](https://www.sosciski.de/editdistance.html)
- **Real-World Applications:** DNA sequencing, plagiarism detection, record linkage, autocorrect

---

## 🚀 Ready to Start?

1. **Start with Scenario 1** (`"logik"`) - 24 dictionary words
2. Calculate edit distance for each word step-by-step
3. Record operations clearly and sort by distance
4. Identify top 3 suggestions
5. **Repeat for Scenarios 2-5** with their respective dictionaries
6. Compare patterns across all 5 scenarios
7. Write your comparative analysis

**Good luck!** By the end, you'll understand not just *how* spell checkers work, but also *why* they make certain suggestions. 📱✨

