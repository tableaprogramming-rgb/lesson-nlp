# Exam Coverage Guide: Module 00 - Mathematical Foundations for NLP

This guide outlines the specific topics, concepts, and skills that will be tested in the upcoming Summative Exam. Use this as your primary checklist for review.

---

## 1. Exam Format
*   **Part 1: Conceptual Understanding** - Multiple Choice
*   **Part 2: Calculation & Operations** -  Problem Solving
*   **Part 3: NLP Applications** - Short Answer / scenarios

---

## 2. Topics to Study

### A. Linear Algebra Fundamentals
*   **Scalars, Vectors, Matrices, Tensors**: Definitions and differences.
    *   *Know strictly*: What a scalar is vs. a vector. 
    *   *Notation*: $\mathbb{R}^n$, shape $(m, n)$, row vector vs. column vector.
*   **Matrix Properties**:
    *   **Square Matrix**: $n \times n$.
    *   **Identity Matrix ($I$)**: Properties ($AI = A$), diagonal of 1s.
    *   **Symmetric Matrix**: $A = A^T$.
    *   **Transpose**: Flipping dimensions $(m, n) \rightarrow (n, m)$.
    *   **Rank**: Linearly independent rows/columns.
    *   **Sparsity**: Sparse (mostly 0s) vs. Dense (mostly non-0s).

### B. Mathematical Operations
*   **Element-wise Operations**:
    *   Scalar Multiplication (scaling a matrix).
    *   Addition/Subtraction (shapes must match).
    *   **Hadamard Product** (element-wise multiplication).
*   **Linear Algebra Operations**:
    *   **Dot Product**: $\mathbf{a} \cdot \mathbf{b} = \sum a_i b_i$. (Know that orthogonal vectors = 0).
    *   **Matrix Multiplication**: The "Row-by-Column" rule. Matching inner dimensions $(m, n) \times (n, p) = (m, p)$.
    *   **Norms**: Calculating **L2 Norm (Magnitude)**: $\sqrt{x^2 + y^2}$.
    *   **Normalization**: Converting a vector to a **Unit Vector** (magnitude = 1).

### C. NLP Representations
*   **One-Hot Encoding**: Definition, sparsity, orthogonality (no semantic similarity).
*   **Bag-of-Words (BoW)**: Counting frequencies, resulting sparsity.
*   **TF-IDF**: Purpose (penalize common words, boost rare ones).
*   **Word Embeddings (Dense Vectors)**:
    *   **Word2Vec / GloVe**: Semantic meaning in vector space.
    *   **Distributional Hypothesis**: "Words in similar contexts have similar meanings."
    *   **Vector Arithmetic**: "King - Man + Woman = Queen".
*   **Matrices in NLP**:
    *   **Document-Term Matrix (DTM)**: Rows=Docs, Cols=Words.
    *   **Term-Document Matrix (TDM)**: Transpose of DTM.
    *   **Co-occurrence Matrix**: Counting word neighbors in a context window.

### D. Similarity & Distances
*   **Euclidean Distance**: Measures physical distance (sensitive to magnitude).
*   **Cosine Similarity**: Measures **angle/orientation** (magnitude invariant).
    *   Range: $[-1, 1]$.
    *   $1$: Identical direction.
    *   $0$: Orthogonal (Unrelated).
    *   $-1$: Opposite.

### E. Advanced Concepts & Applications
*   **Dimensionality Reduction**:
    *   **Curse of Dimensionality**: Why high-dimensional space makes data sparse/distant.
    *   **SVD (Singular Value Decomposition)**: Latent Semantic Analysis (LSA), noise reduction.
    *   **PCA (Principal Component Analysis)**: Finding axes of variance for visualization/compression.
*   **Deep Learning Connections**:
    *   **Embedding Layers**: Function as Look-up Tables.
    *   **Transformers (Attention)**: Use $Q \times K$ matrix multiplication to calculate attention scores.

---

## 3. Formulas to Practice
Ensure you can calculate these by hand (small integers only):
1.  **Dot Product**: $[1, 2] \cdot [3, 4] = (1\times3) + (2\times4) = 11$.
2.  **Magnitude**: $\|[3, 4]\| = \sqrt{3^2 + 4^2} = 5$.
3.  **Matrix Mult**: $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \times \begin{bmatrix} 2 \\ 3 \end{bmatrix} = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$.
4.  **Transpose**: $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}^T = \begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}$.

---

## 4. Key Terminology Checklist
*   [ ] Scalar, Vector, Matrix, Tensor
*   [ ] Dimension, Shape, Rank
*   [ ] Sparse vs. Dense
*   [ ] Orthogonal, Unit Vector, Norm
*   [ ] Dot Product, Hadamard Product, Cross Product (Just know it exists)
*   [ ] Cosine Similarity vs. Euclidean Distance
*   [ ] DTM, TDM, Co-occurrence
*   [ ] SVD, PCA, Latent Topics
*   [ ] Distributional Hypothesis
