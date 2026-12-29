import numpy as np

def activation_derivative(name: str, x: list) -> list:
    """
    Returns one analytical derivative for each input value.
    """
    x = np.array(x, dtype = np.float64)
    
    sigmoid = lambda z: 1 / (1 + np.exp(-z))
    tanh = lambda z: (np.exp(z) - np.exp(-z)) / (np.exp(z) + np.exp(-z))

    d_sigmoid = lambda z: sigmoid(z)*(1 - sigmoid(z))
    d_relu = lambda z: np.where(z <= 0, 0.0, 1.0)
    d_swish = lambda z: sigmoid(z) + z*sigmoid(z)*(1 - sigmoid(z))
    d_tanh = lambda z: 1 - np.tanh(z)**2
    
    if (name == "swish"):
        x = d_swish(x)
    elif (name == "relu"):
        x = d_relu(x)
    elif (name == "tanh"):
        x = d_tanh(x)
    elif (name == "sigmoid"):
        x = d_sigmoid(x)

    return x.tolist()