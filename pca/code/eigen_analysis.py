import numpy as np
import matplotlib.pyplot as plt

# Create 2D dataset
np.random.seed(42)
mean = [0, 0]
cov = [[1, 0.8], [0.8, 1]]  # correlation of 0.8
data = np.random.multivariate_normal(mean, cov, 300)

# Compute covariance matrix
cov_matrix = np.cov(data.T)
print("Covariance Matrix:")
print(cov_matrix)

# Find eigenvalues & eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)
print(f"\nEigenvalues: {eigenvalues}")
print(f"Eigenvectors:\n{eigenvectors}")

# Verify: Largest eigenvalue → direction of max variance
max_idx = np.argmax(eigenvalues)
min_idx = np.argmin(eigenvalues)
print(f"\nLargest eigenvalue: {eigenvalues[max_idx]:.4f} → direction of MAX variance")
print(f"Corresponding eigenvector: {eigenvectors[:, max_idx]}")
print(f"\nSmallest eigenvalue: {eigenvalues[min_idx]:.4f} → direction of MIN variance")
print(f"Corresponding eigenvector: {eigenvectors[:, min_idx]}")

# Verify by projecting data onto eigenvectors
proj_max = data @ eigenvectors[:, max_idx]
proj_min = data @ eigenvectors[:, min_idx]
print(f"\nVariance along max eigenvector: {np.var(proj_max):.4f} (should ≈ eigenvalue {eigenvalues[max_idx]:.4f})")
print(f"Variance along min eigenvector: {np.var(proj_min):.4f} (should ≈ eigenvalue {eigenvalues[min_idx]:.4f})")

# Plot eigenvectors on data
plt.figure(figsize=(8, 8))
plt.scatter(data[:, 0], data[:, 1], alpha=0.4, s=20, label='Data')

# Plot eigenvectors scaled by eigenvalues
origin = np.mean(data, axis=0)
for i, (eigval, eigvec) in enumerate(zip(eigenvalues, eigenvectors.T)):
    scale = np.sqrt(eigval) * 2  # scale by sqrt(eigenvalue) for visualization
    color = 'red' if i == max_idx else 'blue'
    label = f'λ={eigval:.2f} ({"max" if i == max_idx else "min"} variance)'
    plt.arrow(origin[0], origin[1], scale * eigvec[0], scale * eigvec[1],
              head_width=0.1, linewidth=3, color=color, label=label)

plt.xlabel('X')
plt.ylabel('Y')
plt.title('Eigenvectors of Covariance Matrix on Data')
plt.axis('equal')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


