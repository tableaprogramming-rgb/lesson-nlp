import torch

# A tensor is just PyTorch's word for "array that can live on a GPU and
# remembers how it was computed." At this stage, treat it like a numpy array.

# A single embedding-like vector (compare to the word vectors from Module 03)
vector = torch.tensor([0.8, 0.1, 0.5])
print("Vector:", vector)
print("Shape:", vector.shape)

# Stack several vectors into a matrix, same idea as the Document-Term Matrix
# from Module 00, but now each row is a token's embedding instead of a doc.
embeddings = torch.tensor([
    [0.8, 0.1, 0.5],  # "amazing"
    [0.1, 0.7, 0.5],  # "bad"
    [0.5, 0.5, 0.5],  # "the"
])
print("\nEmbedding matrix:")
print(embeddings)
print("Shape:", embeddings.shape)

# Matrix multiplication: project each 3-dim embedding down to 2 dims.
# This is exactly the "Embedding x W" operation used later for Q/K/V.
projection = torch.tensor([
    [1.0, 0.0],
    [0.0, 1.0],
    [0.5, 0.5],
])
projected = embeddings @ projection  # @ is matrix multiply
print("\nProjected (3x3) @ (3x2) ->")
print(projected)
print("Shape:", projected.shape)

# Reshaping: same 6 numbers, different "view" of the data
flat = projected.reshape(-1)
print("\nFlattened:", flat)
