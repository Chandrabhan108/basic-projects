import numpy as np

def matrix_calculator(A, B):
    A, B = np.array(A, dtype=float), np.array(B, dtype=float)
    print("A shape:", A.shape, "B shape:", B.shape)

    print("\nA + B:")
    print(A + B)

    print("\nA * B (element-wise):")
    print(A * B)

    if A.shape[1] == B.shape[0]:
        print("\nA @ B (matrix multiply):")
        print(A @ B)

    print("\nTranspose of A:")
    print(A.T)

    if A.shape[0] == A.shape[1]:
        print("\nDet(A):", round(np.linalg.det(A), 4))

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
matrix_calculator(A, B)