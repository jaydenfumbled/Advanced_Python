"""
Assignment 09: Create a one-dimensional NumPy array of numbers from 1 to 10

np.arange(start, stop) gives numbers from start up to (but not including) stop,
so the stop value is 11.
"""

import numpy as np

arr = np.arange(1, 11)
print(arr)
print("Dimensions:", arr.ndim)    # 1 -> one-dimensional
print("Shape:", arr.shape)        # (10,) -> 10 elements
