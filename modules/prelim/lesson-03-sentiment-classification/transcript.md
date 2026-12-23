# Module 03: Sentiment Classification (Comprehensive)

## 1. The Supervised Learning Framework
Sentiment classification is a **supervised learning** task where we train a model to map an input sequence (text) to a discrete label (Positive, Negative, Neutral).

## 2. Naive Bayes: The Probabilistic Baseline
Naive Bayes is based on **Bayes' Theorem** and the "naive" independence assumption: $P(c|d) \propto P(c) \prod P(w_i|c)$.

### 2.1 The "Naive" Assumption
It assumes that the occurrence of one word is independent of the occurrence of another, given the class.
*   **Reality Check**: This is almost always false in language (e.g., "New York" is not independent), but the model still performs remarkably well for simple classification.

### 2.2 Numerical Stability: Working in Log-Space
Multiplying many small probabilities leads to **Floating Point Underflow**.
*   **The Solution**: We calculate $\log(P(c|d)) = \log(P(c)) + \sum \log(P(w_i|c))$. This converts multiplication into addition and keeps the numbers within a range the computer can handle.

## 3. Logistic Regression: The Discriminative Step
Unlike Naive Bayes (a generative model), Logistic Regression is a **discriminative** model. It learns a decision boundary by assigning a weight ($w$) to every word features.
*   **The Sigmoid Function**: Maps any real-valued number to a probability between 0 and 1: $\sigma(z) = \frac{1}{1 + e^{-z}}$.

---

## References & Further Reading
1.  **Ng, A. Y., & Jordan, M. I. (2002)**. *On discriminative vs. generative classifiers: A comparison of logistic regression and naive Bayes*. NIPS. (The classic comparison between the two models).
2.  **Manning, C. D., et al. (2008)**. *Introduction to Information Retrieval*. Cambridge University Press. (Chapter 13: Text classification and Naive Bayes).
3.  **Wickham, H. (2014)**. *Tidy Data*. Journal of Statistical Software. (Relevant for organizing the features for classification).
4.  **Stanford CS224N**. *Lecture 1 & 2: Word Vectors and Sentiment*. [http://web.stanford.edu/class/cs224n/](http://web.stanford.edu/class/cs224n/)

---
> [!TIP]
> **The Mood Ring Metaphor**: Naive Bayes is like a mood ring that changes color based on the words you use. It doesn't care if your grammar is perfect; it just counts how many "good" vibes vs "bad" vibes it sees.
