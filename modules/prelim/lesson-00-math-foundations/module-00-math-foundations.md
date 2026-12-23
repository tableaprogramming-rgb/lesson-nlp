# Module 00: Mathematical Foundations (Comprehensive)

## 1. Introduction to Linear Algebra for NLP
Natural Language Processing in the modern era is almost entirely built upon **Linear Algebra**. While language feels discrete (words, sentences), computers process it as continuous values in high-dimensional space.

## 2. Vectors: The Atoms of Meaning
Consistent with the **Distributional Hypothesis** (Firth, 1957), words that occur in similar contexts tend to have similar meanings. These meanings are represented as **Vectors**—ordered lists of numbers.

### 2.1 Properties of Vectors
*   **Dimensionality**: A vector in $\mathbb{R}^n$ has $n$ components. In modern LLMs (like GPT-3), $n$ is often 12,288.
*   **Magnitude (Norm)**: The "length" of the vector, calculated as $\|v\| = \sqrt{\sum v_i^2}$.
*   **Direction**: In NLP, the direction of a vector is often more important than its length (leading to Cosine Similarity).

## 3. Matrices: The Contextual Grids
A **Matrix** is a two-dimensional array of numbers ($\mathbb{R}^{m \times n}$). In NLP, we use several types:

### 3.1 Document-Term Matrix (DTM)
A matrix where each row represents a document and each column represents a word from a vocabulary. The values are typically counts or **TF-IDF** scores.

### 3.2 Matrix Dimensions: Rank and Shape
*   **Shape**: Given as $(m, n)$, where $m$ is the number of rows (e.g., number of documents) and $n$ is the number of columns (e.g., vocabulary size).
*   **Rank**: The number of linearly independent rows or columns. In NLP, low-rank approximations (like SVD) are used to compress data.

### 3.3 Special Matrices
*   **Identity Matrix ($I$)**: A square matrix with ones on the diagonal and zeros elsewhere. Multiplying any matrix $A$ by $I$ results in $A$.
*   **Transpose ($A^T$)**: Flipping a matrix over its diagonal. If $A$ is a DTM (Documents $\times$ Words), $A^T$ is a Term-Document Matrix (Words $\times$ Documents).

### 3.4 Representation: Sparse vs. Dense
*   **Sparse**: Most entries are zero (e.g., Bag-of-Words). **One-hot encoding** is the canonical example of a sparse vector where only one dimension holds a '1'.
*   **Dense**: Most entries are non-zero (e.g., Word Embeddings like Word2Vec). These pack a lot of "semantic energy" into a few hundred dimensions.
*   **The Curse of Dimensionality**: As we add more dimensions (features), the volume of the space grows exponentially, making data points very "lonely" or distant from each other. This causes data to become extremely sparse, making patterns harder to find without dimensionality reduction.

### 3.5 Dimensionality Reduction
*   **Singular Value Decomposition (SVD)**: Decomposes a matrix into three components. In NLP (Latent Semantic Analysis), it reveals "latent" hidden topics by keeping only the most important singular values.
*   **Principal Component Analysis (PCA)**: Focuses on "variance." It finds the axes where data is most spread out, allowing us to "squash" a high-dimensional cloud of points into 2D or 3D for visualization (e.g., using **t-SNE** to see word clusters).

### 3.6 Scoring Systems & Matrices
*   **TF-IDF (Term Frequency-Inverse Document Frequency)**: A weighting scheme that penalizes common words (like "the") and rewards rare, meaningful words.
*   **Co-occurrence Matrix**: A square matrix (Words $\times$ Words) that counts how often a pair of words appears within a specific "Context Window" (e.g., "cat" and "mat" appearing within 5 words of each other).
*   **Embedding Layer**: In deep learning (like **BERT**), this is a weight matrix that acts as a numerical look-up table. For a single sentence, BERT outputs a sequence of dense vectors (e.g., $N\_words \times 768$ dimensions).

## 4. Fundamental Operations

### 4.1 Vector Properties
*   **Magnitude (Norm)**: The "length" of the vector.
*   **Unit Vector**: A vector that has been normalized so its magnitude is exactly **1.0**.
*   **Vector Arithmetic**: We can perform math on meaning. For example, in many embedding spaces: $\text{Vector("Queen")} - \text{Vector("Woman")} + \text{Vector("Man")} \approx \text{Vector("King")}$.

### 4.2 Dot Product & Hadamard Product
*   **Dot Product ($\mathbf{a} \cdot \mathbf{b}$)**: A scalar representing projection. It is the core of the **Cosine Similarity** formula: $\text{sim}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \|\mathbf{b}\|}$.
*   **Hadamard Product ($\mathbf{a} \odot \mathbf{b}$)**: Simple element-wise multiplication.

### 4.3 Matrix Multiplication (The Engine)
...
Matrix multiplication $C = AB$ is not element-wise. Instead, each element $C_{i,j}$ is the dot product of the $i$-th row of $A$ and the $j$-th column of $B$.
*   **Matrix-Vector Multiplication**: Used to transform a word vector (e.g., changing its dimension or "projecting" it).
*   **Matrix-Matrix Multiplication**: Used in **Attention Mechanisms** (Transformer models) where we multiply "Queries" by "Keys".

### 4.3 Cosine Similarity
$\frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \|\mathbf{b}\|}$. This is the primary way we measure how "similar" two words or documents are in a vector space. It ranges from -1 (opposite) to 1 (identical).

---

## References & Further Reading
1.  **Firth, J. R. (1957)**. *A synopsis of linguistic theory, 1930-1955*. Philological Society. (Foundation of the Distributional Hypothesis).
2.  **Strang, G. (2016)**. *Introduction to Linear Algebra*. Wellesley-Cambridge Press. (Comprehensive resource for matrix operations).
3.  **Harris, Z. S. (1954)**. *Distributional Structure*. Word, 10(2-3), 146-162.
4.  **NumPy Documentation**. *Linear Algebra (numpy.linalg)*. [https://numpy.org/doc/stable/reference/routines.linalg.html](https://numpy.org/doc/stable/reference/routines.linalg.html)

---
> [!NOTE]
> **Pedagogical Metaphor**: Think of a matrix like a spreadsheet where every word in the dictionary is a column. If a word appears in a document, you put a '1'. If not, '0'. This giant grid is the foundation of how Google and ChatGPT "see" text.
