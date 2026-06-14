import numpy as np
import matplotlib.pyplot as plt

# Create 2D dataset
np.random.seed(42)
mean = [0, 0]
cov = [[1, 0.8], [0.8, 1]]
data = np.random.multivariate_normal(mean, cov, 300)

# 1. Standardize dataset (zero mean, unit variance)
mean_vec = np.mean(data, axis=0)
std_vec = np.std(data, axis=0)
data_std = (data - mean_vec) / std_vec
print("Step 1: Standardized data")
print(f"  Mean after standardization: {np.mean(data_std, axis=0)}")
print(f"  Std after standardization:  {np.std(data_std, axis=0)}")

# 2. Compute covariance matrix
cov_matrix = np.cov(data_std.T)
print(f"\nStep 2: Covariance Matrix:\n{cov_matrix}")

# 3. Compute eigenvalues & eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)
print(f"\nStep 3: Eigenvalues: {eigenvalues}")
print(f"  Eigenvectors:\n{eigenvectors}")

# 4. Sort eigenvectors by eigenvalues (descending)
sorted_idx = np.argsort(eigenvalues)[::-1]
eigenvalues_sorted = eigenvalues[sorted_idx]
eigenvectors_sorted = eigenvectors[:, sorted_idx]
print(f"\nStep 4: Sorted eigenvalues: {eigenvalues_sorted}")
print(f"  Sorted eigenvectors:\n{eigenvectors_sorted}")

# 5. Select top k components
k = 1
W = eigenvectors_sorted[:, :k]  # projection matrix (d x k)
print(f"\nStep 5: Top {k} component(s) (projection matrix W):\n{W}")
print(f"  Explained variance ratio: {eigenvalues_sorted[:k].sum() / eigenvalues_sorted.sum():.4f}")

# 6. Project data onto k principal components
data_projected = data_std @ W
print(f"\nStep 6: Projected data shape: {data_projected.shape}")
print(f"  First 5 projected values:\n{data_projected[:5].flatten()}")

# Visualization
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Original data
axes[0].scatter(data[:, 0], data[:, 1], alpha=0.4, s=20)
axes[0].set_title("Original Data")
axes[0].set_xlabel("X")
axes[0].set_ylabel("Y")
axes[0].axis("equal")
axes[0].grid(True)

# Standardized data with eigenvectors
axes[1].scatter(data_std[:, 0], data_std[:, 1], alpha=0.4, s=20)
origin = [0, 0]
for i in range(len(eigenvalues_sorted)):
    scale = np.sqrt(eigenvalues_sorted[i]) * 2
    vec = eigenvectors_sorted[:, i]
    color = "red" if i == 0 else "blue"
    axes[1].arrow(origin[0], origin[1], scale * vec[0], scale * vec[1],
                  head_width=0.1, linewidth=3, color=color,
                  label=f"PC{i+1} (λ={eigenvalues_sorted[i]:.2f})")
axes[1].set_title("Standardized + Eigenvectors")
axes[1].set_xlabel("X")
axes[1].set_ylabel("Y")
axes[1].axis("equal")
axes[1].legend()
axes[1].grid(True)

# Projected data (1D)
axes[2].hist(data_projected, bins=30, edgecolor="black", alpha=0.7)
axes[2].set_title(f"Projected onto PC1 (k={k})")
axes[2].set_xlabel("PC1")
axes[2].set_ylabel("Count")
axes[2].grid(True)

plt.tight_layout()
plt.show()
