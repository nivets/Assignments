import numpy as np
import matplotlib.pyplot as plt

# Generate 2D correlated data
np.random.seed(42)
mean = [0, 0]
cov = [[1, 0.8], [0.8, 1]]  # correlation of 0.8
data = np.random.multivariate_normal(mean, cov, 300)

# Plot original data
plt.figure(figsize=(10, 8))
plt.subplot(2, 2, 1)
plt.scatter(data[:, 0], data[:, 1], alpha=0.5, s=20)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Original 2D Correlated Data')
plt.axis('equal')
plt.grid(True)

# Manually choose direction vectors and project
# Direction 1: along x-axis (angle = 0)
v1 = np.array([1, 0])
# Direction 2: diagonal (angle = 45 degrees) - max variance direction
v2 = np.array([1, 1]) / np.sqrt(2)
# Direction 3: perpendicular to diagonal (angle = 135 degrees)
v3 = np.array([-1, 1]) / np.sqrt(2)

# Project points onto each direction (dot product)
proj1 = data @ v1  # projection onto x-axis
proj2 = data @ v2  # projection onto diagonal
proj3 = data @ v3  # projection onto anti-diagonal

# Compare variances
print("Variance comparison:")
print(f"  Original X variance:        {np.var(data[:, 0]):.4f}")
print(f"  Original Y variance:        {np.var(data[:, 1]):.4f}")
print(f"  Projection onto [1,0]:      {np.var(proj1):.4f}")
print(f"  Projection onto [1,1]/√2:   {np.var(proj2):.4f}  <-- max variance direction")
print(f"  Projection onto [-1,1]/√2:  {np.var(proj3):.4f}  <-- min variance direction")

# Plot projections with direction vectors
plt.subplot(2, 2, 2)
plt.scatter(data[:, 0], data[:, 1], alpha=0.3, s=20)
scale = 3
plt.arrow(0, 0, scale*v1[0], scale*v1[1], head_width=0.1, color='red', linewidth=2, label='[1,0]')
plt.arrow(0, 0, scale*v2[0], scale*v2[1], head_width=0.1, color='green', linewidth=2, label='[1,1]/√2')
plt.arrow(0, 0, scale*v3[0], scale*v3[1], head_width=0.1, color='blue', linewidth=2, label='[-1,1]/√2')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Direction Vectors')
plt.axis('equal')
plt.legend(['data', '[1,0]', '[1,1]/√2', '[-1,1]/√2'])
plt.grid(True)

# Plot histogram of projections
plt.subplot(2, 2, 3)
plt.hist(proj1, bins=25, alpha=0.5, color='red', label=f'[1,0] var={np.var(proj1):.2f}')
plt.hist(proj2, bins=25, alpha=0.5, color='green', label=f'[1,1]/√2 var={np.var(proj2):.2f}')
plt.hist(proj3, bins=25, alpha=0.5, color='blue', label=f'[-1,1]/√2 var={np.var(proj3):.2f}')
plt.xlabel('Projected Value')
plt.ylabel('Count')
plt.title('Projection Distributions')
plt.legend()
plt.grid(True)

# Sweep all angles to find maximum variance direction
angles = np.linspace(0, np.pi, 180)
variances = []
for angle in angles:
    v = np.array([np.cos(angle), np.sin(angle)])
    proj = data @ v
    variances.append(np.var(proj))

plt.subplot(2, 2, 4)
plt.plot(np.degrees(angles), variances, 'k-', linewidth=2)
max_idx = np.argmax(variances)
plt.axvline(np.degrees(angles[max_idx]), color='green', linestyle='--',
            label=f'Max variance at {np.degrees(angles[max_idx]):.0f}°')
plt.xlabel('Angle (degrees)')
plt.ylabel('Variance')
plt.title('Variance vs Projection Direction')
plt.legend()
plt.grid(True)

print(f"\nMax variance direction: {np.degrees(angles[max_idx]):.0f}° (≈45° for equal-variance correlated data)")

plt.tight_layout()
plt.show()
