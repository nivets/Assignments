import numpy as np
import matplotlib.pyplot as plt

# Create 2D dataset
np.random.seed(42)
mean = [0, 0]
cov = [[1, 0.8], [0.8, 1]]
data = np.random.multivariate_normal(mean, cov, 300)

# Standardize
mean_vec = np.mean(data, axis=0)
std_vec = np.std(data, axis=0)
data_std = (data - mean_vec) / std_vec

# PCA (manual)
cov_matrix = np.cov(data_std.T)
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)
sorted_idx = np.argsort(eigenvalues)[::-1]
eigenvalues_sorted = eigenvalues[sorted_idx]
eigenvectors_sorted = eigenvectors[:, sorted_idx]

# Project data onto PCA axes (full rotation, keep both components)
data_rotated = data_std @ eigenvectors_sorted

# --- Plot ---
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Left: Original data with both original axes and PCA axes
ax = axes[0]
ax.scatter(data_std[:, 0], data_std[:, 1], alpha=0.3, s=20, color="gray")
ax.set_title("Before PCA: Original Axes vs PCA Axes")

# Original axes
ax.axhline(0, color="black", linewidth=0.5, linestyle="--")
ax.axvline(0, color="black", linewidth=0.5, linestyle="--")
ax.annotate("X (original)", xy=(2.5, 0.1), fontsize=10, color="black")
ax.annotate("Y (original)", xy=(0.1, 2.5), fontsize=10, color="black")

# PCA axes (eigenvectors)
origin = [0, 0]
colors = ["red", "blue"]
for i in range(2):
    vec = eigenvectors_sorted[:, i]
    scale = np.sqrt(eigenvalues_sorted[i]) * 2.5
    ax.arrow(origin[0], origin[1], scale * vec[0], scale * vec[1],
             head_width=0.08, linewidth=3, color=colors[i],
             label=f"PC{i+1} (λ={eigenvalues_sorted[i]:.2f})")
    # Draw negative direction too
    ax.arrow(origin[0], origin[1], -scale * vec[0], -scale * vec[1],
             head_width=0.08, linewidth=3, color=colors[i], alpha=0.4)

ax.set_xlabel("X (original)")
ax.set_ylabel("Y (original)")
ax.axis("equal")
ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.legend(loc="upper left")
ax.grid(True, alpha=0.3)

# Right: Data after PCA rotation (aligned with new axes)
ax = axes[1]
ax.scatter(data_rotated[:, 0], data_rotated[:, 1], alpha=0.3, s=20, color="gray")
ax.set_title("After PCA: Data Aligned with Principal Axes")

# New axes
ax.axhline(0, color="red", linewidth=1.5, linestyle="-", alpha=0.7)
ax.axvline(0, color="blue", linewidth=1.5, linestyle="-", alpha=0.7)
ax.annotate("PC1 (max variance)", xy=(1.5, 0.15), fontsize=10, color="red")
ax.annotate("PC2 (min variance)", xy=(0.1, 1.8), fontsize=10, color="blue")

ax.set_xlabel("PC1")
ax.set_ylabel("PC2")
ax.axis("equal")
ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.grid(True, alpha=0.3)

plt.suptitle("PCA = Rotation to Align Data with Directions of Maximum Variance", fontsize=12, y=1.02)
plt.tight_layout()
plt.show()

# Print stats to show alignment
print("Before PCA (standardized):")
print(f"  Covariance matrix:\n{np.cov(data_std.T).round(4)}")
print(f"  Off-diagonal (correlation): {np.cov(data_std.T)[0,1]:.4f}")

print("\nAfter PCA (rotated):")
print(f"  Covariance matrix:\n{np.cov(data_rotated.T).round(4)}")
print(f"  Off-diagonal (correlation): {np.cov(data_rotated.T)[0,1]:.4f} ≈ 0 (decorrelated!)")

print(f"\nVariance along PC1: {np.var(data_rotated[:, 0]):.4f} (eigenvalue: {eigenvalues_sorted[0]:.4f})")
print(f"Variance along PC2: {np.var(data_rotated[:, 1]):.4f} (eigenvalue: {eigenvalues_sorted[1]:.4f})")
