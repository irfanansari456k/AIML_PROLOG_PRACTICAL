# Practical 26: Min-Max Scaling and Standardization

try:
    import numpy as np
    from sklearn.preprocessing import MinMaxScaler, StandardScaler
except ImportError:
    print("Install required packages: python -m pip install numpy scikit-learn")
    raise SystemExit

data = np.array([[10], [20], [30], [40], [50]], dtype=float)

minmax = MinMaxScaler()
standard = StandardScaler()

print("Original data:")
print(data.flatten())
print("After Min-Max Scaling:")
print(minmax.fit_transform(data).flatten())
print("After Standardization:")
print(standard.fit_transform(data).flatten())
