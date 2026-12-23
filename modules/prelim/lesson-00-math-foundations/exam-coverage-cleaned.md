# Exam Coverage Guide: Module 00 - Mathematical Foundations for NLP

This guide outlines the specific topics, concepts, and skills that will be tested in the Summative Exam.

---

## 1. Exam Format & Structure

**Total Items: 36**

| Part | Format | Items | Focus |
|------|--------|-------|-------|
| **Part 1** | Multiple Choice | 30 | Conceptual understanding & definitions |
| **Part 2** | Calculations | 5 | Problem solving & operations |
| **Part 3** | Application | 1 | Real-world NLP synthesis |

---

## 2. Topics to Study

### A. Linear Algebra Fundamentals

**Scalars, Vectors, Matrices, Tensors**
- Definitions and differences
- Notation: $\mathbb{R}^n$, shape $(m, n)$, row vs. column vectors

**Matrix Properties**
- Square Matrix: $n \times n$
- Identity Matrix ($I$): Properties ($AI = A$), diagonal of 1s
- Symmetric Matrix: $A = A^T$
- Transpose: Flipping dimensions $(m, n) \rightarrow (n, m)$
- Rank: Linearly independent rows/columns
- Sparsity: Sparse (mostly 0s) vs. Dense (mostly non-0s)

### B. Mathematical Operations

**Element-wise Operations**
- Scalar Multiplication (scaling a matrix)
- Addition/Subtraction (shapes must match)
- Hadamard Product (element-wise multiplication) *(Not tested)*

**Linear Algebra Operations**
- Dot Product: $\mathbf{a} \cdot \mathbf{b} = \sum a_i b_i$ (orthogonal vectors = 0)
- Matrix Multiplication: Row-by-Column rule, matching inner dimensions
- Norms: L2 Norm (Magnitude): $\sqrt{x^2 + y^2}$
- Normalization: Converting to Unit Vector (magnitude = 1)

### C. NLP Representations

**Vector Representations**
- One-Hot Encoding: Definition, sparsity, orthogonality
- Bag-of-Words (BoW): Counting frequencies, resulting sparsity
- TF-IDF: Purpose (penalize common words, boost rare ones)
- Word Embeddings (Dense Vectors):
  - Distributional Hypothesis: "Words in similar contexts have similar meanings"
  - Dense vs Sparse characteristics

**Matrices in NLP**
- Document-Term Matrix (DTM): Rows=Docs, Cols=Words
- Term-Document Matrix (TDM): Transpose of DTM
- Co-occurrence Matrix: Counting word neighbors *(Theory only)*

### D. Similarity & Distances

**Euclidean Distance**
- Measures physical distance (sensitive to magnitude)
- Affected by both direction and magnitude

**Cosine Similarity**
- Measures angle/orientation (magnitude invariant)
- Range: $[-1, 1]$
- $1$: Identical direction
- $0$: Orthogonal (Unrelated)
- $-1$: Opposite directions

### E. Advanced Concepts

**Dimensionality Reduction**
- Curse of Dimensionality: High dimensions → data isolation
- SVD (Singular Value Decomposition): Latent Semantic Analysis (LSA), noise reduction
- PCA (Principal Component Analysis): Finding variance axes

**Deep Learning Connections**
- Embedding Layers: Function as Look-up Tables
- Transformers (Attention): $Q \times K$ matrix multiplication basics

---

## 3. Formulas to Practice

Ensure you can calculate these by hand (small integers only):

1. **Dot Product**: $[1, 2] \cdot [3, 4] = (1 \times 3) + (2 \times 4) = 11$

2. **Magnitude**: $\|[3, 4]\| = \sqrt{3^2 + 4^2} = 5$

3. **Matrix Transpose**: $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}^T = \begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}$

4. **Scalar Multiplication**: $3 \times \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 3 & 6 \\ 9 & 12 \end{bmatrix}$

5. **Vector Addition**: $[1, 2] + [3, 4] = [4, 6]$

6. **Matrix Multiplication Compatibility**: $(m \times n) \times (n \times p) = (m \times p)$

---

## 4. Key Terminology Checklist

- [ ] Scalar, Vector, Matrix, Tensor
- [ ] Dimension, Shape, Rank
- [ ] Sparse vs. Dense
- [ ] Orthogonal, Unit Vector, Norm
- [ ] Dot Product, Scalar Product
- [ ] Cosine Similarity vs. Euclidean Distance
- [ ] DTM, TDM
- [ ] SVD, PCA
- [ ] Distributional Hypothesis
- [ ] Identity Matrix, Transpose
- [ ] Sparsity, One-Hot Encoding
- [ ] Word Embeddings, Dense Vectors

---

## 5. What's Tested

### **Part 1: Conceptual Understanding (30 items)**

Core concepts from the module:
- Vector representation and the Distributional Hypothesis (3-4 items)
- Matrix properties and notation (8-10 items)
- Similarity metrics: Cosine vs. Euclidean (6-8 items)
- Dimensionality reduction concepts (3-4 items)
- NLP representations: BoW, TF-IDF, dense vectors (6-8 items)

### **Part 2: Calculation & Operations (5 items)**

Practical problem-solving:
- Dot product calculation
- Matrix transpose
- Scalar multiplication
- Vector magnitude (L2 Norm)
- Matrix dimensions and compatibility

### **Part 3: NLP Applications (1 item)**

Synthesis question:
- Interpreting cosine similarity value in real-world context
- Understanding implications for semantic analysis

---

## 6. Study Strategy

### **Week 1: Foundations**
- Master vector/matrix basics
- Practice dot products and transposes
- Understand One-Hot vs. Dense representations

### **Week 2: Operations & Applications**
- Work through all calculation problems
- Connect operations to NLP use cases
- Study similarity metrics deeply

### **Week 3: Review**
- Take full practice exam
- Focus on weak areas
- Review terminology

---

## 7. Common Mistakes to Avoid

1. **Matrix multiplication**: Remember inner dimensions must match
2. **Transpose**: Dimensions swap $(m, n) \to (n, m)$
3. **Cosine similarity range**: Always -1 to 1, not 0 to 1
4. **Sparsity**: More zeros = more sparse, not more dense
5. **Orthogonal vectors**: Dot product is 0, not undefined

---

## 8. Quick Reference: Formula Sheet

| Concept | Formula | Example |
|---------|---------|---------|
| Dot Product | $a \cdot b = \sum a_i b_i$ | $[1,2] \cdot [3,4] = 11$ |
| L2 Norm | $\|v\| = \sqrt{\sum v_i^2}$ | $\|[3,4]\| = 5$ |
| Cosine Similarity | $\cos(\theta) = \frac{a \cdot b}{\|a\|\|b\|}$ | Range: $[-1, 1]$ |
| Matrix Mult | $(m \times n) \times (n \times p) = (m \times p)$ | $(5 \times 10) \times (10 \times 2) = (5 \times 2)$ |
| Transpose | $(m \times n)^T = (n \times m)$ | $(3 \times 5)^T = (5 \times 3)$ |
| Identity Property | $AI = A$ | Works for compatible dimensions |

---

## 9. Exam Tips

✅ **DO:**
- Read questions carefully
- Show your work on calculations
- Use proper notation
- Check matrix/vector dimensions

❌ **DON'T:**
- Assume all matrices are square
- Confuse Cosine Similarity with distance
- Forget about sparsity in BoW representations
- Rush through conceptual questions

---

**Total Study Time Estimate (according ni AI lol XD): 4-7 hours**

Good luck preparing! 🎓
