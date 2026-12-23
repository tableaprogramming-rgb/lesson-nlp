import numpy as np

# Let's create a simple Document-Term Matrix
# Rows = 3 Documents
# Columns = 4 Words ("the", "nlp", "logic", "pizza")

dtm = np.array([
    [1, 1, 0, 0], # Doc 1: "the nlp"
    [1, 0, 1, 0], # Doc 2: "the logic"
    [0, 0, 0, 1]  # Doc 3: "pizza"
])

print("Document-Term Matrix:")
print(dtm)

# Accessing a single vector (Doc 1)
doc_1_vector = dtm[0]
print(f"\nVector for Document 1: {doc_1_vector}")

# Transposing the matrix (Term-Document Matrix)
tdm = dtm.T
print("\nTerm-Document Matrix (Transposed):")
print(tdm)

# Simple Dot Product (Similarity check)
# Do Doc 1 and Doc 2 share common words?
dot_product = np.dot(dtm[0], dtm[1])
print(f"\nSimilarity between Doc 1 and Doc 2: {dot_product}")
