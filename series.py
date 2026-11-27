"""
Assignment 08: Create a Pandas Series with ten random numbers

1. Import NumPy and Pandas.
2. seed(42) fixes the random numbers so they are the same on every run.
3. randint makes 10 whole numbers from 1 to 100.
4. pd.Series() wraps them and adds an index from 0 to 9.
"""

import numpy as np
import pandas as pd

np.random.seed(42)
data = np.random.randint(1, 101, 10)

s = pd.Series(data)
print(s)
