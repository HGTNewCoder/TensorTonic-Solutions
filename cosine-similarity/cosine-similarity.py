import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    vec_a = np.asarray(a, dtype = float)
    vec_b = np.asarray(b, dtype = float)
    denom = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)
    cos = np.dot(vec_a, vec_b)/denom if denom != 0 else 0
    return cos