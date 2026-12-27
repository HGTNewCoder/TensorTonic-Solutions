import numpy as np

def sigmoid_squeeze_analysis(x: list) -> dict:
    """
    Returns sigmoid bounds and saturation flags in a dictionary.
    """
    epsilon = 0.0001
    
    def sigmoid(value):
        return 1 / (1 + np.exp(-value))

    def is_saturated(value):
        if (min(sigmoid(value), 1-sigmoid(value)) < epsilon):
            return True
        else:
            return False
    
    bounds = []
    is_saturated_list = []
    x = np.array(x, dtype = np.float64)

    for value in x:
        lower_bound = max(0, 1 - np.exp(-value))
        sig = sigmoid(value)
        upper_bound = min(1, np.exp(value))

        bounds.append([lower_bound, sig, upper_bound])
        is_saturated_list.append(is_saturated(value))
    
    return {"bounds": bounds, "is_saturated": is_saturated_list}