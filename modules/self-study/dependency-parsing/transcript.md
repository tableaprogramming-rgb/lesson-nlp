# Module 06: Dependency Parsing (Comprehensive)

## 1. Understanding Syntax
While RNNs understand sequences, they don't explicitly understand **Syntax**—the structural rules that govern how words relate to each other. **Dependency Parsing** is the task of identifying the grammatical relationships between words (Chen & Manning, 2014).

## 2. Dependency vs. Constituency
*   **Constituency Parsing**: Views sentences as being made of nested phrases (NP, VP).
*   **Dependency Parsing**: Views sentences as a set of binary relationships (triples: *Governor*, *Relation*, *Dependent*).
    *   *Example*: In "The dog ran," *ran* is the root, and *dog* is its nominal subject (`nsubj`).

## 3. Transition-Based Parsing
One of the most efficient ways to parse is using a **Stack** and a **Buffer**.
*   **Actions**: `SHIFT` (move word to stack), `LEFT-ARC` (create relationship to the left), `RIGHT-ARC` (create relationship to the right).
*   **Neural Parsing**: Modern parsers use a neural network to predict the next action based on the state of the stack and buffer.

## 4. Universal Dependencies (UD)
The **Universal Dependencies** project is a framework for cross-linguistically consistent grammatical annotation (Nivre et al., 2016). It allows us to apply the same parsing logic across hundreds of different languages.

---

## References & Further Reading
1.  **Chen, D., & Manning, C. D. (2014)**. *A Fast and Accurate Dependency Parser using Neural Networks*. EMNLP. (The breakthrough paper for neural parsing).
2.  **Nivre, J., et al. (2016)**. *Universal Dependencies v1: A Multilingual Treebank Collection*. LREC.
3.  **Kübler, S., McDonald, R., & Nivre, J. (2009)**. *Dependency Parsing*. Synthesis Lectures on Human Language Technologies.
4.  **Stanford Parser Documentation**. [https://nlp.stanford.edu/software/lex-parser.shtml](https://nlp.stanford.edu/software/lex-parser.shtml)

---
> [!NOTE]
> **The Skeleton Metaphor**: If words are the flesh of a sentence, Dependency Parsing is the **skeleton**. It shows you what is holding the meaning together, even if the words are rearranged.
