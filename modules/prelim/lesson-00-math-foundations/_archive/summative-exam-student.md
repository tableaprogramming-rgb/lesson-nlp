# Summative Exam: Module 00 - Mathematical Foundations for NLP (Student Version)

**Name:** ____________________  
**Date:** ____________________  
**Score:** ___________________

---

## Part 1: Conceptual Understanding (50 Items)
*Instruction: Choose the best answer for each question.*

1. What is the fundamental mathematical structure used to represent words in NLP?
   a) Individual Strings  
   b) Scalar counts  
   c) Vectors  
   d) Document IDs

2. According to the Distributional Hypothesis, words that occur in similar contexts have:
   a) Similar meanings  
   b) Different vectors  
   c) No mathematical relationship  
   d) Sparse representations only

3. In a Document-Term Matrix (DTM), what do the rows typically represent?
   a) Individual words  
   b) Vocabulary size  
   c) Specific documents  
   d) Document titles

4. What does the "Shape" of a matrix $(m, n)$ represent in standard matrix notation?
   a) The total number of zeros  
   b) The magnitude of the vectors  
   c) The dimensions (Rows, Columns)  
   d) The rank of the matrix

5. Which of the following is a characteristic of a Sparse Matrix?
   a) Mostly zeros  
   b) High density of non-zero values  
   c) Always a square matrix  
   d) Used primarily for word embeddings

6. According to Module 00, Word2Vec represents each word as a vector where most entries are non-zero. This type of representation is specifically called a:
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

9. If a matrix has a shape of $(100, 5000)$, what is the vocabulary size if it is a DTM?
   a) 5000  
   b) 100  
   c) 5100  
   d) 500,000

10. In the cosine similarity formula $(a \cdot b) / (\|a\|\|b\|)$, the numerator requires computing a specific operation between the two vectors. This operation is called the:
    a) Matrix addition  
    b) Dot product  
    c) Scalar division  
    d) Transposition

11. According to the definition of matrix rank, the "Rank" of a matrix indicates:
    a) The number of linearly independent rows/columns  
    b) The total number of rows  
    c) The size of the vocabulary  
    d) The sum of all elements

12. A "One-Hot" vector is an example of:
    a) A dense representation  
    b) A matrix  
    c) A sparse representation  
    d) A contextual embedding

13. In high-dimensional space, the "length" of a vector is known as its:
    a) Shape  
    b) Rank  
    c) Magnitude (Norm)  
    d) Dimension

14. In NLP, cosine similarity is preferred over Euclidean distance for measuring word similarity because cosine similarity specifically measures the __________ between two vectors, which captures semantic orientation regardless of magnitude.
    a) Euclidean distance  
    b) Sum of vector components  
    c) Matrix multiplication speed  
    d) Angle

15. According to the module, methods like SVD and PCA are used in NLP to find "latent" (hidden) semantic structures. The primary purpose of these dimensionality reduction techniques is to:
    a) Compress information and remove noise  
    b) Increase the vocabulary size  
    c) Make matrices scan faster  
    d) Increase the number of features for better accuracy

16. A Term-Document Matrix (TDM) is the __________ of a Document-Term Matrix.
    a) Inverse  
    b) Determinant  
    c) Identity  
    d) Transpose

17. In Module 00, it is stated that a specific type of modern NLP model uses matrix multiplication to compute how much each word in a sequence should "focus on" every other word. This computation is performed in the __________ mechanism of which model type?
    a) Attention (Transformers)  
    b) N-grams  
    c) Regex  
    d) Rule-based systems

18. In $\mathbb{R}^{12288}$, what does 12,288 represent?
    a) The number of documents  
    b) The total word count  
    c) The dimensionality of the vector  
    d) The rank of the hidden layer

19. If two vectors are orthogonal (at a 90-degree angle), their dot product is:
    a) 1  
    b) -1  
    c) 0  
    d) Infinity

20. What is the standard mathematical term for a matrix with an equal number of rows and columns?
    a) Square matrix  
    b) Sparse matrix  
    c) Vector  
    d) Scalar

21. What is the range of Cosine Similarity?
    a) -1 to 1  
    b) 0 to 1  
    c) $-\infty$ to $\infty$  
    d) 1 to 100

22. A Bag-of-Words model represents a document as a vector where each dimension corresponds to a vocabulary word, and the value is the word count. Because most words in the vocabulary do NOT appear in any given document, the resulting representation is a:
    a) Dense vector  
    b) List of strings  
    c) Low-dimensional embedding  
    d) Sparse matrix

23. When we multiply a matrix by a scalar, we:
    a) Change its shape  
    b) Only multiply the diagonal elements  
    c) Multiply every element by that scalar  
    d) Calculate its inverse

24. The diagonal of an Identity Matrix consists of:
    a) Zeros  
    b) Ones  
    c) Random values  
    d) Vocabulary counts

25. TF-IDF stands for:
    a) Total Frequency - Inverse Document Frequency  
    b) Text Frequency - Internal Document Filter  
    c) Term Frequency - Inverse Document Frequency  
    d) Term Fusion - Integrated Data Format

26. Module 00 identifies several operations central to NLP's mathematical pipeline: addition, dot product, matrix multiplication, and transposition. Which of the following operations is explicitly described in the module as the "Engine" of neural networks?
    a) Matrix Multiplication  
    b) Addition  
    c) Dot Product  
    d) Average pooling

27. A vector with a magnitude of 1 is called a:
    a) Sparse vector  
    b) Unit vector  
    c) Null vector  
    d) Identity vector

28. The module states that while language "feels discrete (words, sentences)," computers must process it differently. Specifically, Linear Algebra allows NLP systems to represent language as:
    a) A set of If/Else rules  
    b) A database of strings  
    c) A sequence of characters only  
    d) Continuous values in space

29. What happens to the shape of a matrix $(3, 5)$ after transposition?
    a) It remains $(3, 5)$  
    b) It becomes $(5, 3)$  
    c) It becomes $(8, 8)$  
    d) It becomes $(1, 15)$

30. In NLP, the process of converting raw text (such as sentences or documents) into numerical representations suitable for mathematical operations is called feature extraction. The primary output of this process is:
    a) Vectors  
    b) Deleted documents  
    c) Font changes  
    d) Translation tables

31. Euclidean distance is sensitive to:
    a) Only direction  
    b) Only magnitude  
    c) Neither  
    d) Both magnitude and direction

32. Dot product is also known as:
    a) Cross product  
    b) Vector sum  
    c) Scalar product  
    d) Matrix division

33. According to the module, word embeddings place words that occur in similar contexts (per the Distributional Hypothesis) close together in vector space. This allows embeddings to:
    a) Capture semantic relationships  
    b) Be 1 million dimensions by default  
    c) Always remain sparse  
    d) Avoid using matrices entirely

34. A $(1, n)$ matrix is essentially a:
    a) Column vector  
    b) Row vector  
    c) Scalar  
    d) Square matrix

35. A $(m, 1)$ matrix is essentially a:
    a) Row vector  
    b) Scalar  
    c) Identity matrix  
    d) Column vector

36. Matrix multiplication $AB$ is possible only if:
    a) They have the same shape  
    b) Rows of $A$ = Columns of $B$  
    c) Columns of $A$ = Rows of $B$  
    d) Both are square

37. According to the module, as we add more dimensions, the "volume" of space grows exponentially, causing data points to become isolated. This phenomenon is known as the:
    a) Curse of Dimensionality  
    b) Sparse Matrix Expansion  
    c) Identity Crisis  
    d) Vector Overflow

38. SVD stands for:
    a) Scalar Variable Decomposition  
    b) Serial Vector Distribution  
    c) Semantic Value Determination  
    d) Singular Value Decomposition

39. PCA (Principal Component Analysis) is used for:
    a) Increasing dimensionality  
    b) Calculating dot products  
    c) Reducing dimensionality  
    d) Inverting matrices

40. If Cosine Similarity is 1, the vectors are:
    a) Orthogonal  
    b) Opposite  
    c) Identical in direction  
    d) Completely different

41. According to Module 00, if two word vectors have a cosine similarity of 0, the relationship between the vectors is described as:
    a) Perpendicular (Orthogonal)  
    b) Parallel  
    c) Equal  
    d) Dense

42. The module demonstrates that word embeddings support algebraic operations on meaning. The analogy "Queen - Woman + Man ≈ King" specifically demonstrates the capability known as:
    a) Matrix Inversion  
    b) Sparse Modeling  
    c) One-hot encoding  
    d) Vector Arithmetic

43. Which type of matrix, mentioned in the notes as tracking word frequencies within a "context window," stores word-word associations?
    a) DTM  
    b) Co-occurrence Matrix  
    c) Identity Matrix  
    d) Sparse Matrix (General)

44. According to the module, when we want to change the dimensionality of a word vector — for example, reducing a 12,288-dimensional vector to 768 dimensions — we multiply it by a specific type of matrix called a:
    a) Scalar  
    b) String  
    c) Zero matrix  
    d) Transformation Matrix

45. The element-wise product of two matrices is called the:
    a) Dot product  
    b) Matrix product  
    c) Hadamard product  
    d) Inverse product

46. In Transformer models, the attention scores between every pair of tokens in a sequence are collectively stored in a two-dimensional numerical structure. This structure is a:
    a) Matrix  
    b) List  
    c) Dictionary  
    d) Scalar

47. A matrix $A$ where $A = A^T$ is called:
    a) Sparse  
    b) Identity  
    c) Orthogonal  
    d) Symmetric

48. The module describes the Embedding Layer as a structure where each row corresponds to a word in the vocabulary, and the columns represent the embedding dimensions. Functionally, given a word's integer ID, the layer performs a row-retrieval operation. This makes the Embedding Layer essentially a:
    a) Search function  
    b) Look-up table  
    c) Sorting algorithm  
    d) Random generator

49. The module notes that matrix multiplication is the "Engine" of NLP neural networks. GPUs are preferred hardware for this operation because matrix multiplication:
    a) Can be highly parallelized  
    b) Is a rare operation  
    c) Only uses integers  
    d) Is more accurate than addition

50. The module opens by stating that "NLP in the modern era is almost entirely built upon Linear Algebra." The fundamental reason given is that:
    a) Computers don't understand text directly  
    b) Language is naturally numeric  
    c) Because statistical methods alone cannot handle word order  
    d) Standard calculus is insufficient

---

## Part 2: Calculation & Operations (30 Items)
*Instruction: Solve the following problems. Show your work or select the correct result.*

51. Calculate the dot product of $\mathbf{a} = [1, 2, 3]$ and $\mathbf{b} = [4, 5, 6]$.
52. Given $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, find $A^T$.
53. Given $B = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$, find $3B$.
54. Calculate the L2 Norm (Magnitude) of vector $\mathbf{v} = [3, 4]$.
55. If $A$ has shape $(5, 10)$ and $B$ has shape $(10, 2)$, what is the shape of $AB$?
56. Perform matrix multiplication: $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \times \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$.
57. What is the result of multiplying any matrix $M$ by the Identity Matrix $I$?
58. Normalize vector $\mathbf{v} = [1, 1]$ to a unit vector. (Answer in decimal format, rounded to 3 decimal places).
59. Given a DTM $D$ of shape $(10, 100)$, identify the number of documents.
60. Find the sum of $A + B$ where $A = [1, 2]$ and $B = [3, 4]$.
61. Is the product $\begin{bmatrix} 1 & 2 \end{bmatrix} \times \begin{bmatrix} 3 \\ 4 \end{bmatrix}$ a scalar or a matrix?
62. Calculate the dot product: $[0, 1, 0] \cdot [1, 0, 1]$.
63. Find the transpose of $\begin{bmatrix} 1 & 0 & 1 \end{bmatrix}$.
64. If word "Apple" is $[1, 0, 0]$ and "Orange" is $[0, 1, 0]$, what is their Cosine Similarity?
65. Calculate $\|v\|$ for $v = [1, 1, 1, 1]$.
66. Multiply $\begin{bmatrix} 2 & 3 \end{bmatrix}$ by scalar $0.5$.
67. Given $C = A^T$, if $A$ is $(20, 5)$, what is the shape of $C$?
68. Subtract vector $\mathbf{y} = [2, 2]$ from $\mathbf{x} = [5, 10]$.
69. What is the $i, j$ entry of the Identity Matrix $I_3$ at $(1, 2)$? (Note: Use 1-based indexing).
70. If $A = [2, 4]$ and $B = [1, 3]$, find the Hadamard product $A \odot B$.
71. Calculate the magnitude of $v = [0, 0, 5, 0]$.
72. If a matrix $M$ has 500 rows and 500 columns, how many diagonal elements does it have?
73. Perform: $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}$.
74. Find the rank of $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.
75. If a matrix is "Sparse", and $10\%$ of its entries are non-zero, how many non-zero entries are there in a $(100, 100)$ matrix?
76. Calculate the dot product: $[2, -1] \cdot [3, 2]$.
77. Find the norm $\|v\|$ where $v = [8, 6]$.
78. If $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, calculate $A^2$.
79. What is the transpose of a column vector?
80. Calculate the angle (in degrees) if Cosine Similarity is $1$.

---

## Part 3: NLP Applications (10 Items)
*Instruction: Provide brief explanations (2-3 complete sentences) for the following scenarios.*

81. **Context Window**: Explain how a Co-occurrence Matrix tracks which words appear near each other based on neighbor counts.
82. **Search Engine**: Why would a search engine use the Transpose of a Document-Term Matrix (Inverted Index) to look up keywords?
83. **Compression**: Why is SVD (Singular Value Decomposition) useful for identifying "latent" topics in massive text datasets?
84. **Embeddings**: Explain why dense vectors are preferred over sparse vectors for capturing semantic "Synonyms".
85. **Transformers**: Explain the specific role of matrix multiplication in the "Attention" mechanism (referring to $Q, K, V$ matrices).
86. **Sentiment**: How could Cosine Similarity be used to determine if a tweet is "Happy" or "Sad" given reference vectors?
87. **BoW vs BERT**: Describe the shape and depth of the *output embedding matrix* for a single 10-word document in BERT compared to a Bag-of-Words representation.
88. **Clustering**: How does Euclidean Distance help in grouping similar news articles together in vector space?
89. **Projection**: Explain how a model uses PCA to "Project" high-dimensional word clusters into 2D or 3D space for human visualization.
90. **Interpretation**: Given a cosine similarity of **0.95** between two sentence vectors, what does this tell you about their relationship?
