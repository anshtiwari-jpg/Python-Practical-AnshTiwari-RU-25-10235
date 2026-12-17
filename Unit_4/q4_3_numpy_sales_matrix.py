# Name: Ansh Tiwari
# ERP ID: RU-25-10235
# Unit: 4
# Question Number: 4.3

import numpy as np

np.set_printoptions(precision=2, suppress=True, linewidth=110)
rng = np.random.default_rng(42)

flat = rng.uniform(100, 500, 120).round(2)
matrix = flat.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)
stores = ["Store A", "Store B", "Store C", "Store D"]

matrix[[3, 11, 20], [0, 2, 3]] = -1
print("Shape of matrix :", matrix.shape)
print("Shape of weekly :", weekly.shape)
print("Invalid entries :", int((matrix < 0).sum()))

masked = np.ma.masked_less(matrix, 0)
medians = np.ma.median(masked, axis=0).filled()
matrix = np.where(matrix < 0, medians, matrix)
weekly = matrix.reshape(3, 10, 4)
print("\nColumn medians used for replacement:", medians)
print("Invalid entries after cleaning:", int((matrix < 0).sum()))

print("\n--- Row-wise (per day) ---")
print("Sum (first 5 days) :", matrix.sum(axis=1)[:5])
print("Mean(first 5 days) :", matrix.mean(axis=1)[:5])
print("Best store per day (argmax, first 5):", [stores[i] for i in matrix.argmax(axis=1)[:5]])

print("\n--- Column-wise (per store) ---")
print("Sum    :", matrix.sum(axis=0))
print("Mean   :", matrix.mean(axis=0))
print("Std    :", matrix.std(axis=0))
print("Argmax (best day, 1-based):", matrix.argmax(axis=0) + 1)

print("\n--- Slices ---")
print("Block 2 (days 11-20), Store C sales:", weekly[1, :, 2])
print("First 5 days, Stores B & C:\n", matrix[:5, 1:3])
print("Mean of each 10-day block per store:\n", weekly.mean(axis=1))

p90 = np.percentile(matrix, 90)
outliers = matrix[matrix > p90]
print(f"\n90th percentile = {p90:.2f}; outliers ({outliers.size}):", np.sort(outliers))
days, cols = np.where(matrix > p90)
print("Outlier positions (day, store):", list(zip((days + 1).tolist(), [stores[c] for c in cols])))

share = matrix / matrix.sum(axis=0) * 100
print("\nPercentage share of each store's monthly total (first 3 days):\n", share[:3])
with_tax = matrix * 1.18
print("Sales with 18% tax (first 3 days):\n", with_tax[:3])
normalized = (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)
print("Z-score normalized (first 3 days):\n", normalized[:3])
