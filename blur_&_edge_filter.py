import numpy as np

def convolve2d(image, kernel):
    h, w = image.shape
    kh, kw = kernel.shape
    out = np.zeros((h - kh + 1, w - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            region = image[i:i+kh, j:j+kw]
            out[i, j] = np.sum(region * kernel)
    return out

# Small 6x6 image (simulating grayscale)
img = np.array([
    [10, 20, 30, 40, 50, 60],
    [15, 25, 35, 45, 55, 65],
    [20, 30, 40, 50, 60, 70],
    [25, 35, 45, 55, 65, 75],
    [30, 40, 50, 60, 70, 80],
    [35, 45, 55, 65, 75, 85]
], dtype=float)

# Blur kernel (average)
blur = np.ones((3, 3)) / 9
blurred = convolve2d(img, blur)
print("Blurred (top-left):")
print(np.round(blurred[:3, :3], 2))

# Edge detection kernel (Sobel-like)
edge = np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], dtype=float)
edges = convolve2d(img, edge)
print("Edges (top-left):")
print(edges[:3, :3].astype(int))