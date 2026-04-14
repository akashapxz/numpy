import numpy as np

# ----------------------------
# 1. ARRAY CREATION
# ----------------------------
a = np.array([1, 2, 3])
b = np.zeros((2, 2))
c = np.ones((2, 3))
d = np.arange(0, 10, 2)
e = np.linspace(0, 1, 5)

print("Array:", a)
print("Zeros:\n", b)
print("Ones:\n", c)
print("Arange:", d)
print("Linspace:", e)

# ----------------------------
# 2. ARRAY PROPERTIES
# ----------------------------
print("Shape:", a.shape)
print("Size:", a.size)
print("Data type:", a.dtype)

# ----------------------------
# 3. RESHAPING
# ----------------------------
arr = np.arange(6)
reshaped = arr.reshape(2, 3)
print("Reshaped:\n", reshaped)

# ----------------------------
# 4. INDEXING & SLICING
# ----------------------------
print("Element:", a[1])
print("Slice:", d[1:4])

# ----------------------------
# 5. BROADCASTING
# ----------------------------
x = np.array([1, 2, 3])
print("Broadcast add:", x + 10)

# ----------------------------
# 6. ARITHMETIC OPERATIONS
# ----------------------------
y = np.array([4, 5, 6])
print("Add:", x + y)
print("Multiply:", x * y)

# ----------------------------
# 7. AGGREGATE FUNCTIONS
# ----------------------------
print("Sum:", np.sum(x))
print("Mean:", np.mean(x))
print("Std:", np.std(x))
print("Max:", np.max(x))

# ----------------------------
# 8. RANDOM
# ----------------------------
rand = np.random.rand(2, 2)
rand_int = np.random.randint(0, 10, (2, 2))
print("Random:\n", rand)
print("Random Int:\n", rand_int)

# ----------------------------
# 9. MATRIX OPERATIONS
# ----------------------------
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])

print("Dot Product:\n", np.dot(m1, m2))
print("Transpose:\n", m1.T)

# ----------------------------
# 10. LINEAR ALGEBRA
# ----------------------------
print("Determinant:", np.linalg.det(m1))
print("Inverse:\n", np.linalg.inv(m1))

# ----------------------------
# 11. STACKING & SPLITTING
# ----------------------------
stacked = np.vstack((x, y))
print("Stacked:\n", stacked)

split = np.array_split(d, 2)
print("Split:", split)

# ----------------------------
# 12. BOOLEAN MASKING
# ----------------------------
arr = np.array([1, 2, 3, 4, 5])
print("Greater than 2:", arr[arr > 2])

# ----------------------------
# 13. COPY vs VIEW
# ----------------------------
a_copy = arr.copy()
a_copy[0] = 100
print("Original:", arr)
print("Copy:", a_copy)

# ----------------------------
# 14. SAVE & LOAD
# ----------------------------
np.save("data.npy", arr)
loaded = np.load("data.npy")
print("Loaded:", loaded)