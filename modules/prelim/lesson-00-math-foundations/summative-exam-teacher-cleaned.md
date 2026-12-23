# Summative Exam: Module 00 - Math Foundations (Teacher's Version - CLEANED)

**Total Items: 50** (39 Conceptual + 10 Calculations + 1 Application)

---

## Part 1: Conceptual Understanding (39 Items)

| # | Question | Choices | Answer | Explanation |
|---|---|---|---|---|
| 1 | In NLP, computers convert words into mathematical structures for computation. According to the module, the primary structure used to represent a single word as an ordered list of numbers is: | a) Individual Strings<br>b) Scalar counts<br>c) Vectors<br>d) Document IDs | c (Vectors) | Vectors represent words as geometric points in a multi-dimensional space. |
| 2 | The Distributional Hypothesis proposes that words appearing in similar contexts tend to have: | a) Similar meanings<br>b) Different vectors<br>c) No mathematical relationship<br>d) Sparse representations only | a (Similar meanings) | "You shall know a word by the company it keeps." |
| 3 | What does each row in a Document-Term Matrix (DTM) correspond to? | a) Individual words<br>b) Vocabulary size<br>c) Specific documents<br>d) Document titles | c (Specific documents) | In DTM, the row index $i$ corresponds to the $i$-th document. |
| 4 | What does the shape notation $(m, n)$ represent? | a) The total number of zeros<br>b) The magnitude of vectors<br>c) The dimensions (Rows, Columns)<br>d) The rank of the matrix | c (The dimensions) | $(m, n)$ always refers to rows then columns. |
| 5 | Which of the following defines sparsity? | a) Mostly zeros<br>b) High density of non-zero values<br>c) Always a square matrix<br>d) Used for word embeddings | a (Mostly zeros) | Sparsity is the defining trait of BoW matrices. |
| 6 | Word2Vec represents words as vectors where most entries are non-zero. This is called a: | a) Sparse representation<br>b) TDM<br>c) Identity matrix<br>d) Dense vector | d (Dense vector) | Word2Vec packs semantic signal into non-zero entries. |
| 7 | What is the primary property of the Identity Matrix ($I$)? | a) Acts as multiplicative neutral element<br>b) Inverts matrices<br>c) Calculates cosine similarity<br>d) Performs dimensionality reduction | a (Acts as multiplicative neutral element) | $AI = A$. |
| 8 | The operation of "flipping" a matrix over its diagonal is called: | a) Inversion<br>b) Normalization<br>c) Transposition<br>d) Multiplication | c (Transposition) | Swapping rows for columns. |
| 9 | In a DTM with shape $(100, 5000)$, what does 5000 represent? | a) Unique terms in vocabulary<br>b) Number of documents<br>c) Total tokens<br>d) Possible bigrams | a (Unique terms) | Columns represent unique vocabulary. |
| 10 | In the formula $(a \cdot b) / (\|a\|\|b\|)$, what is the numerator? | a) Matrix addition<br>b) Dot product<br>c) Scalar division<br>d) Transposition | b (Dot product) | $\mathbf{a} \cdot \mathbf{b}$ measures overlap. |
| 11 | Matrix Rank indicates: | a) Linearly independent rows/columns<br>b) Total number of rows<br>c) Vocabulary size<br>d) Sum of all elements | a (Linearly independent rows/columns) | Rank measures information density without redundancy. |
| 12 | A One-Hot vector is an example of: | a) Dense representation<br>b) Matrix<br>c) Sparse representation<br>d) Contextual embedding | c (Sparse representation) | One 1 and many 0s. |
| 13 | The "length" of a vector from the origin is called: | a) Shape<br>b) Rank<br>c) Magnitude (Norm)<br>d) Dimension | c (Magnitude (Norm)) | L2 Norm measures vector length. |
| 14 | Cosine similarity is preferred because it measures the __________ between vectors: | a) Euclidean distance<br>b) Sum of components<br>c) Multiplication speed<br>d) Angle | d (Angle) | Focuses on direction (meaning) not magnitude. |
| 15 | The primary purpose of SVD/PCA in NLP is to: | a) Compress info and remove noise<br>b) Increase vocabulary size<br>c) Scan matrices faster<br>d) Increase features | a (Compress info and remove noise) | Discovers latent semantic topics. |
| 16 | What mathematical operation converts DTM to TDM? | a) Inverse<br>b) Determinant<br>c) Identity<br>d) Transpose | d (Transpose) | $TDM = DTM^T$. |
| 17 | In $\mathbb{R}^{12288}$, what does 12,288 represent? | a) Number of documents<br>b) Total word count<br>c) Dimensionality of vector<br>d) Rank of hidden layer | c (Dimensionality of vector) | Vector exists in n-dimensional space. |
| 18 | When vectors are orthogonal (90°), their dot product equals: | a) 1<br>b) -1<br>c) 0<br>d) Infinity | c (0) | Perpendicular vectors have no projection. |
| 19 | A matrix with equal rows and columns is called: | a) Square matrix<br>b) Sparse matrix<br>c) Vector<br>d) Scalar | a (Square matrix) | $n \times n$ matrix. |
| 20 | What is the range of Cosine Similarity values? | a) -1 to 1<br>b) 0 to 1<br>c) $-\infty$ to $\infty$<br>d) 1 to 100 | a (-1 to 1) | From opposite (-1) to identical (1). |
| 21 | Bag-of-Words model representation is: | a) Dense vector<br>b) List of strings<br>c) Low-dimensional embedding<br>d) Sparse matrix | d (Sparse matrix) | Most words don't appear in a document. |
| 22 | When multiplying a matrix by a scalar: | a) Shape changes<br>b) Only diagonals multiply<br>c) Every element multiplies by scalar<br>d) Inverse calculated | c (Every element multiplies by scalar) | Definition of scalar multiplication. |
| 23 | The diagonal of an Identity Matrix consists of: | a) Zeros<br>b) Ones<br>c) Random values<br>d) Vocabulary counts | b (Ones) | $I$ has 1s on diagonal. |
| 24 | TF-IDF stands for: | a) Total Frequency - Inverse Document Frequency<br>b) Text Frequency - Internal Document Filter<br>c) Term Frequency - Inverse Document Frequency<br>d) Term Fusion - Integrated Data Format | c (Term Frequency - Inverse Document Frequency) | Common retrieval metric. |
| 25 | A vector with magnitude 1 is called: | a) Sparse vector<br>b) Unit vector<br>c) Null vector<br>d) Identity vector | b (Unit vector) | Normalized vector. |
| 26 | Linear Algebra enables NLP to represent language as: | a) If/Else rules<br>b) Database of strings<br>c) Character sequences<br>d) Continuous values in space | d (Continuous values in space) | Computers process continuous vectors. |
| 27 | Shape $(3, 5)$ transposed becomes: | a) $(3, 5)$<br>b) $(5, 3)$<br>c) $(8, 8)$<br>d) $(1, 15)$ | b ($(5, 3)$) | Dimensions swap. |
| 28 | Feature extraction's primary output is: | a) Vectors<br>b) Deleted documents<br>c) Font changes<br>d) Translation tables | a (Vectors) | Raw text becomes numerical vectors. |
| 29 | Euclidean distance is sensitive to: | a) Only direction<br>b) Only magnitude<br>c) Neither<br>d) Both magnitude and direction | d (Both magnitude and direction) | Measures straight-line distance. |
| 30 | Dot product is also known as: | a) Cross product<br>b) Vector sum<br>c) Scalar product<br>d) Matrix division | c (Scalar product) | Produces a single number. |
| 31 | A $(1, n)$ matrix is: | a) Column vector<br>b) Row vector<br>c) Scalar<br>d) Square matrix | b (Row vector) | Horizontal matrix. |
| 32 | A $(m, 1)$ matrix is: | a) Row vector<br>b) Scalar<br>c) Identity matrix<br>d) Column vector | d (Column vector) | Vertical matrix. |
| 33 | Matrix multiplication $AB$ requires: | a) Same shape<br>b) Rows of $A$ = Columns of $B$<br>c) Columns of $A$ = Rows of $B$<br>d) Both square | c (Columns of $A$ = Rows of $B$) | Inner dimensions must match. |
| 34 | High-dimensional space causing data isolation is: | a) Curse of Dimensionality<br>b) Sparse Matrix Expansion<br>c) Identity Crisis<br>d) Vector Overflow | a (Curse of Dimensionality) | Exponential volume growth. |
| 35 | SVD stands for: | a) Scalar Variable Decomposition<br>b) Serial Vector Distribution<br>c) Semantic Value Determination<br>d) Singular Value Decomposition | d (Singular Value Decomposition) | Decomposes into $U, \Sigma, V^T$. |
| 36 | PCA is primarily used for: | a) Increasing dimensionality<br>b) Calculating dot products<br>c) Reducing dimensionality<br>d) Inverting matrices | c (Reducing dimensionality) | Projects onto highest variance axes. |
| 37 | When Cosine Similarity equals 1: | a) Orthogonal<br>b) Opposite<br>c) Identical direction<br>d) Completely different | c (Identical direction) | $cos(0°) = 1$. |
| 38 | When Cosine Similarity equals 0: | a) Perpendicular (Orthogonal)<br>b) Parallel<br>c) Equal<br>d) Dense | a (Perpendicular (Orthogonal)) | $cos(90°) = 0$. |
| 39 | A matrix where $A = A^T$ is called: | a) Sparse<br>b) Identity<br>c) Orthogonal<br>d) Symmetric | d (Symmetric) | Identical to its own transpose. |

---

## Part 2: Calculation & Operations (10 Items)

| # | Question | Answer |
|---|---|---|
| 1 | Calculate dot product: $\mathbf{a} = [1, 2, 3]$ and $\mathbf{b} = [4, 5, 6]$ | 32 |
| 2 | Find transpose: $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ | $\begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}$ |
| 3 | Scalar multiplication: $3 \times \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ | $\begin{bmatrix} 15 & 0 \\ 0 & 6 \end{bmatrix}$ |
| 4 | L2 Norm of $\mathbf{v} = [3, 4]$ | 5 |
| 5 | Shape of $AB$ where $A$ is $(5, 10)$ and $B$ is $(10, 2)$ | $(5, 2)$ |
| 6 | Document count in DTM of shape $(10, 100)$ | 10 |
| 7 | Vector sum: $[1, 2] + [3, 4]$ | $[4, 6]$ |
| 8 | Transpose of $(20, 5)$ matrix | $(5, 20)$ |
| 9 | Vector subtraction: $[5, 10] - [2, 2]$ | $[3, 8]$ |
| 10 | Diagonal elements in $(500, 500)$ matrix | 500 |

---

## Part 3: NLP Applications (1 Item)

| # | Question | Expected Answer |
|---|---|---|
| 1 | **Similarity Interpretation**: If two sentence vectors have cosine similarity of **0.95**, what does this indicate? Explain the semantic meaning and applications. | **0.95 indicates**: sentences point in nearly identical direction in semantic space. **Mathematically**: high-confidence paraphrases or near-duplicates with same underlying intent. **Applications**: detecting paraphrased content, identifying near-duplicate documents, recognizing semantically equivalent questions in Q&A systems. |

---

## Removed Items (40 Total)

**Part 1 Removed** (11 items): 17, 26, 33, 42-46, 48-50
- Focused on Transformers, advanced concepts, and neural network architecture details beyond module scope

**Part 2 Removed** (20 items): 56-58, 61-66, 69-71, 73-77
- Overlapped with Part 1 or tested advanced variations
- Kept only essential operation problems

**Part 3 Removed** (9 items): 81-89
- Context Window, Search Engine, Compression, Dense vs. Sparse, Attention, Sentiment, BoW vs. BERT, Clustering, PCA Visualization
- Kept only Similarity Interpretation as standalone application

---

## Summary

- **Part 1**: 39 core conceptual items (focused on fundamental concepts)
- **Part 2**: 10 essential calculation items (practical operations)
- **Part 3**: 1 comprehensive NLP application item (synthesis)
- **Total**: 50 items
