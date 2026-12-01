import numpy as np

np.random.seed(1)

# True relation: y = 3x + 5 + noise
X = np.linspace(0, 10, 50)
y = 3 * X + 5 + np.random.normal(0, 1, 50)

# Add a column of ones for the intercept
X_b = np.column_stack([X, np.ones_like(X)])

# Solve using least squares
coeffs, residuals, rank, sv = np.linalg.lstsq(X_b, y, rcond=None)
slope, intercept = coeffs
print("Slope:", round(slope, 3))
print("Intercept:", round(intercept, 3))

# Predict on new data
X_new = np.array([5.0, 15.0])
y_pred = slope * X_new + intercept
print("Predictions:", np.round(y_pred, 3))

# R-squared
y_fit = X_b @ coeffs
ss_res = np.sum((y - y_fit) ** 2)
ss_tot = np.sum((y - y.mean()) ** 2)
r2 = 1 - ss_res / ss_tot
print("R^2:", round(r2, 4))