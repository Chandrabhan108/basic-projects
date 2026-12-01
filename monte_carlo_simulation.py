import numpy as np

np.random.seed(7)

N = 1_000_000

# Random points in a 1x1 square
x = np.random.rand(N)
y = np.random.rand(N)

# Points inside the quarter circle of radius 1
inside = (x**2 + y**2) <= 1
count = inside.sum()

pi_est = 4 * count / N
print("Points:", N)
print("Inside:", count)
print("Estimated pi:", round(pi_est, 5))
print("True pi:", round(np.pi, 5))
print("Error:", round(abs(pi_est - np.pi), 5))

# Estimate the integral of sin(x) from 0 to pi
u = np.random.uniform(0, np.pi, N)
integral_est = np.pi * np.mean(np.sin(u))
print("Integral of sin(x) from 0 to pi:", round(integral_est, 5))
print("True value: 2.0")