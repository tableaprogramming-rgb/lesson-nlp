# Module 02: Topic Modeling (Comprehensive)

## 1. Introduction to Unsupervised Learning in NLP
Topic modeling is a major application of **unsupervised learning**. Unlike classification, where we have predefined labels, topic modeling discovers the hidden (latent) semantic structure in a large collection of documents without prior tagging.

## 2. Matrix Factorization Techniques
The core of topic modeling is the decomposition of a large Document-Term Matrix into smaller, more interpretable sub-matrices.

### 2.1 Latent Semantic Analysis (LSA/SVD)
LSA uses **Singular Value Decomposition (SVD)** to reduce the dimensionality of the Document-Term Matrix (Deerwester et al., 1990).
*   **The Math**: $A = U \Sigma V^T$.
    *   $A$: Original Document-Term Matrix.
    *   $U$: Document-Topic Matrix.
    *   $\Sigma$: Importance of each topic (Singular values).
    *   $V^T$: Topic-Word Matrix.

### 2.2 Non-negative Matrix Factorization (NMF)
NMF is an alternative to SVD where all matrices are constrained to have only non-negative values (Lee & Seung, 1999).
*   **Why non-negative?** It produces an "additive" model where topics are built by adding parts together. This makes the results much more interpretable for text.
*   **Application**: Identifying themes in news articles or social media feeds.

## 3. Probabilistic Approaches (Contextual Note)
Beyond matrix factorization, **Latent Dirichlet Allocation (LDA)** (Blei et al., 2003) uses a generative probabilistic model to assign words to topics.

---

## References & Further Reading
1.  **Deerwester, S., et al. (1990)**. *Indexing by Latent Semantic Analysis*. Journal of the American Society for Information Science. (The seminal paper on SVD for text).
2.  **Lee, D. D., & Seung, H. S. (1999)**. *Learning the parts of objects by non-negative matrix factorization*. Nature. (Introduced NMF to the broader scientific community).
3.  **Blei, D. M., et al. (2003)**. *Latent Dirichlet Allocation*. Journal of Machine Learning Research.
4.  **Howard, J., & Gugger, S. (2020)**. *Deep Learning for Coders with fastai and PyTorch*. O'Reilly Media. (Chapter on NLP covers NMF/SVD in a code-first way).
5.  **Fast.ai Documentation**. *NLP Course: Topic Modeling with SVD & NMF*. [https://course19.fast.ai/videos/?lesson=4](https://course19.fast.ai/videos/?lesson=4)

---
> [!IMPORTANT]
> **The Spice Rack Analogy**: Every document is a meal. A topic is a spice (Cumin, Sugar, Salt). Topic modeling tells you which spices were used to cook the meal, even if you weren't in the kitchen when it was made.
