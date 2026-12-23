# Summative Exam Outline: Module 00 - Mathematical Foundations

This outline prepares students for a summative assessment on the mathematical prerequisites for NLP, focusing on Linear Algebra (Vectors and Matrices).

## Exam Structure

### Part 1: Conceptual Understanding (Multiple Choice / True-False)
**Objective**: Test the theoretical grasp of how math relates to language.
*   **Vector Spaces**: Why are words represented as directions?
*   **Dimensions**: The meaning of $n$-dimensional space in LLMs.
*   **Sparse vs. Dense**: When to use Bag-of-Words vs. Embeddings.
*   **Matrix Role**: Identifying DTM and TDM.

### Part 2: Calculation & Operations (Problem Solving)
**Objective**: Test functional competence in matrix manipulation.
*   **Vector Norms**: Calculating the magnitude (L2 distance).
*   **Dot Product**: Manual calculation of $\mathbf{a} \cdot \mathbf{b}$.
*   **Matrix Multiplication**: Basic $2 \times 2$ or $3 \times 3$ multiplication problems.
*   **Transpose**: Converting a DTM to a TDM.
*   **Identity Matrix**: Understanding the result of $AI = A$.

### Part 3: NLP Applications (Short Answer / Case Study)
**Objective**: Test the ability to apply math to real-world NLP problems.
*   **Cosine Similarity Analysis**: Given two vectors, are they similar? (Calculation provided, interpretation required).
*   **Dimension Reduction**: Explain why we might use a low-rank approximation (Rank) for efficiency.
*   **Attention Foundation**: Briefly explain how matrix multiplication enables models like Transformers to "attend" to different words.

## Sample Questions

### Question 1 (Conceptual)
Which of the following best describes a **Sparse Matrix** in the context of NLP?
a) A matrix where most values are non-zero (e.g., Word2Vec).
b) A matrix where most values are zero (e.g., One-Hot Encoding).
c) A matrix that only contains word embeddings.

### Question 2 (Operation)
Calculate the **Transpose** ($A^T$) of the following Document-Term Matrix:
$$A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$$

### Question 3 (Case Study)
You are comparing two sentence vectors using **Cosine Similarity**. Sentence A and B have a similarity score of **0.95**. What does this tell you about the relationship between the two sentences?

## Topics Covered (Full Scope)
1.  **Vector Spaces**: Word representation as directions in $n$-dimensional space (ℝⁿ).
2.  **Matrix Structures**: DTM vs. TDM (Transpose), Co-occurrence Matrices, and Embedding Layers.
3.  **Dimensionality**: Sparse vs. Dense, the **Curse of Dimensionality**, and PCA/SVD for latent structures.
4.  **Operations**: Dot Product (Cosine Similarity), Hadamard Product, and Matrix Multiplication (The Engine).
5.  **Applications**: Inverted Indices, Transformers (Attention), and Semantic Arithmetic.

## Grading Rubric (Item Distribution)
*   **Part 1: Conceptual Recall**: ~56% (50 items)
*   **Part 2: Mathematical Precision**: ~33% (30 items)
*   **Part 3: Applied Interpretation**: ~11% (10 items)
