import numpy as np

readings = np.array([24.5, 25.0, 26.0, 25.5])
print("Readings:", readings)
print("Shape:", readings.shape)
print("Dimensions:", readings.ndim)
print("Data type:", readings.dtype)
print("Zeros:", np.zeros(4))
print("Range:", np.arange(0, 12, 3))
print("Even spacing:", np.linspace(0, 1, 5))
print("Calibrated readings:", readings + 0.5)
print("Mean:", readings.mean())
