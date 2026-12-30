import numpy as np

def chain_rule_3layer(w1: float, w2: float, w3: float, x: float) -> dict:
    """
    Returns chain-rule factors and analytical and numerical gradients.
    """
    h = 0.00001
    def sigmoid(z):
        return 1 / (1 + np.exp(-z))
    
    z1 = w1*x
    z2 = w2*sigmoid(z1)
    z3 = w3*sigmoid(z2)
    
    d3 = sigmoid(z3) * (1 - sigmoid(z3))
    d2 = sigmoid(z2) * (1 - sigmoid(z2))
    d1 = sigmoid(z1) * (1 - sigmoid(z1))

    factors = [d3, w3, d2, w2, d1, x]
    analytical_gradient = d3 * w3 * d2 * w2 * d1 * x
    numerical_gradient = (sigmoid(w3*(sigmoid(w2*sigmoid((w1+h)*x)))) - sigmoid(w3*(sigmoid(w2*sigmoid(x*(w1-h)))))) / (2*h)
    answer = {
        "factors": factors,
        "analytical_gradient": analytical_gradient,
        "numerical_gradient": numerical_gradient
    }

    return answer