import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.array(x, dtype = np.float64)
    erf_vec = np.vectorize(math.erf)
    x = x* 0.5 * (1 + (erf_vec(x / np.sqrt(2))))
    return x