import numpy as np

# A very simple Document-Term Matrix (DTM)
# Rows = Documents, Columns = Words ("data", "science", "pizza", "sauce")
dtm = np.array([
    [5, 4, 0, 0], # Doc 1: Heavy on data/science
    [4, 5, 0, 0], # Doc 2: Heavy on data/science
    [0, 0, 5, 4], # Doc 3: Heavy on pizza/sauce
    [0, 0, 4, 5]  # Doc 4: Heavy on pizza/sauce
])

print("Document-Term Matrix:")
print(dtm)

# Simple SVD
u, s, vh = np.linalg.svd(dtm)

print("\nSingular Values (Importance of topics):")
print(s)

# The first two "concepts" should be very clear
print("\nTop 2 Topics (Word weights):")
print(vh[:2])
# You should see high weights for words 0 & 1 in topic 1, and words 2 & 3 in topic 2.
