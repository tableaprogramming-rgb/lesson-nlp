# Summative Exam: Module 00 - Mathematical Foundations for NLP (Student Version - CLEANED)

**Name:** ____________________
**Date:** ____________________
**Score:** ___________________

**Total Items: 50** (39 Multiple Choice + 10 Calculations + 1 Application)

---

## Part 1: Conceptual Understanding (39 Multiple Choice Items)

*Instruction: Choose the best answer for each question.*

1. In NLP, computers convert words into mathematical structures for computation. According to the module, the primary structure used to represent a single word as an ordered list of numbers is:
   a) Individual Strings
   b) Scalar counts
   c) Vectors
   d) Document IDs

2. The Distributional Hypothesis proposes that words appearing in similar contexts tend to have:
   a) Similar meanings
   b) Different vectors
   c) No mathematical relationship
   d) Sparse representations only

3. In a Document-Term Matrix (DTM), what does each row correspond to?
   a) Individual words
   b) Vocabulary size
   c) Specific documents
   d) Document titles

4. What does the "Shape" ç of a matrix represent?
   a) The total number of zeros
   b) The magnitude of the vectors
   c) The dimensions (Rows, Columns)
   d) The rank of the matrix

5. Which of the following defines sparsity?
   a) Mostly zeros
   b) High density of non-zero values
   c) Always a square matrix
   d) Used primarily for word embeddings

6. Word2Vec represents each word as a vector where most entries are non-zero. This type is:
   a) Sparse representation
   b) TDM
   c) Identity matrix
   d) Dense vector

7. What is the primary purpose of the Identity Matrix ($I$)?
   a) To act as a multiplicative neutral element ($AI = A$)
   b) To invert a matrix
   c) To calculate cosine similarity
   d) To perform dimensionality reduction

8. The process of "flipping" a matrix over its diagonal is called:
   a) Inversion
   b) Normalization
   c) Transposition
   d) Multiplication

9. If a DTM has shape $(100, 5000)$, what does 5000 represent?
   a) The number of unique terms in the vocabulary
   b) The number of documents
   c) The total number of tokens
   d) The number of possible bigrams

10. In the formula $(a \cdot b) / (\|a\|\|b\|)$, the numerator represents:
    a) Matrix addition
    b) Dot product
    c) Scalar division
    d) Transposition

11. Matrix Rank indicates:
    a) The number of linearly independent rows/columns
    b) The total number of rows
    c) The size of the vocabulary
    d) The sum of all elements

12. A One-Hot vector is an example of:
    a) A dense representation
    b) A matrix
    c) A sparse representation
    d) A contextual embedding

13. The "length" of a vector from the origin is called:
    a) Shape
    b) Rank
    c) Magnitude (Norm)
    d) Dimension

14. Cosine similarity is preferred because it measures the __________ between vectors:
    a) Euclidean distance
    b) Sum of vector components
    c) Matrix multiplication speed
    d) Angle

15. The primary purpose of dimensionality reduction techniques (SVD/PCA) is to:
    a) Compress information and remove noise
    b) Increase the vocabulary size
    c) Make matrices scan faster
    d) Increase the number of features

16. What mathematical operation converts a DTM into a TDM?
    a) Inverse
    b) Determinant
    c) Identity
    d) Transpose

17. In $\mathbb{R}^{12288}$, what does 12,288 represent?
    a) The number of documents
    b) The total word count
    c) The dimensionality of the vector
    d) The rank of the hidden layer

18. When two vectors are orthogonal (90° angle), their dot product equals:
    a) 1
    b) -1
    c) 0
    d) Infinity

19. A matrix with an equal number of rows and columns is called:
    a) Square matrix
    b) Sparse matrix
    c) Vector
    d) Scalar

20. What is the range of possible Cosine Similarity values?
    a) -1 to 1
    b) 0 to 1
    c) $-\infty$ to $\infty$
    d) 1 to 100

21. A Bag-of-Words model representation is:
    a) Dense vector
    b) List of strings
    c) Low-dimensional embedding
    d) Sparse matrix

22. When multiplying a matrix by a scalar, the result is:
    a) Change its shape
    b) Only multiply the diagonal elements
    c) Multiply every element by that scalar
    d) Calculate its inverse

23. The diagonal of an Identity Matrix consists of:
    a) Zeros
    b) Ones
    c) Random values
    d) Vocabulary counts

24. TF-IDF stands for:
    a) Total Frequency - Inverse Document Frequency
    b) Text Frequency - Internal Document Filter
    c) Term Frequency - Inverse Document Frequency
    d) Term Fusion - Integrated Data Format

25. A vector with magnitude exactly 1 is called:
    a) Sparse vector
    b) Unit vector
    c) Null vector
    d) Identity vector

26. Linear Algebra enables NLP to represent language as:
    a) A set of If/Else rules
    b) A database of strings
    c) A sequence of characters only
    d) Continuous values in space

27. When a $(3, 5)$ matrix is transposed, the result is:
    a) $(3, 5)$
    b) $(5, 3)$
    c) $(8, 8)$
    d) $(1, 15)$

28. Feature extraction's primary output is:
    a) Vectors
    b) Deleted documents
    c) Font changes
    d) Translation tables

29. Euclidean distance is sensitive to:
    a) Only direction
    b) Only magnitude
    c) Neither
    d) Both magnitude and direction

30. The dot product is also known as:
    a) Cross product
    b) Vector sum
    c) Scalar product
    d) Matrix division

31. A $(1, n)$ matrix is essentially a:
    a) Column vector
    b) Row vector
    c) Scalar
    d) Square matrix

32. A $(m, 1)$ matrix is essentially a:
    a) Row vector
    b) Scalar
    c) Identity matrix
    d) Column vector

33. Matrix multiplication $AB$ is possible only if:
    a) They have the same shape
    b) Rows of $A$ = Columns of $B$
    c) Columns of $A$ = Rows of $B$
    d) Both are square

34. As we add dimensions, space volume grows exponentially, causing isolation. This is:
    a) Curse of Dimensionality
    b) Sparse Matrix Expansion
    c) Identity Crisis
    d) Vector Overflow

35. SVD stands for:
    a) Scalar Variable Decomposition
    b) Serial Vector Distribution
    c) Semantic Value Determination
    d) Singular Value Decomposition

36. PCA (Principal Component Analysis) is primarily used for:
    a) Increasing dimensionality
    b) Calculating dot products
    c) Reducing dimensionality
    d) Inverting matrices

37. When Cosine Similarity equals 1, vectors are:
    a) Orthogonal
    b) Opposite
    c) Identical in direction
    d) Completely different

38. When Cosine Similarity equals 0, vectors are:
    a) Perpendicular (Orthogonal)
    b) Parallel
    c) Equal
    d) Dense

39. A matrix $A$ where $A = A^T$ is called:
    a) Sparse
    b) Identity
    c) Orthogonal
    d) Symmetric

---

## Part 2: Calculation & Operations (10 Items)

*Instruction: Solve the following problems. Show your work when possible.*

1. Calculate the dot product of $\mathbf{a} = [1, 2, 3]$ and $\mathbf{b} = [4, 5, 6]$.

2. Given $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, find $A^T$ (transpose).

3. Given $B = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$, find $3B$ (scalar multiplication).

4. Calculate the L2 Norm of vector $\mathbf{v} = [3, 4]$.

5. If matrix $A$ has shape $(5, 10)$ and matrix $B$ has shape $(10, 2)$, what is the shape of $AB$?

6. Given a DTM $D$ of shape $(10, 100)$, how many documents are in this corpus?

7. Find the sum: $[1, 2] + [3, 4]$.

8. Given matrix $A$ has shape $(20, 5)$, if $C = A^T$, what is the shape of $C$?

9. Vector subtraction: $[5, 10] - [2, 2]$.

10. A matrix $M$ has 500 rows and 500 columns. How many diagonal elements does it have?

---

## Part 3: NLP Applications (1 Item)

*Instruction: Provide a complete explanation (3-4 sentences) for the scenario.*

1. **Similarity Interpretation**: If two sentence vectors have a cosine similarity of **0.95**, what does this high score indicate about the relationship between the sentences? Explain what this mathematical value tells you about their semantic meaning and describe potential applications.

---

## Answer Grid

### Part 1 (Conceptual)
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

| 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

---

**Good luck! Remember to show your work on Part 2.**
