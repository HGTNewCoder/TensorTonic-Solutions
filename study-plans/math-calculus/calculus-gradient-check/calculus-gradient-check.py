import numpy as np

def gradient_check(f_name: str, x: float, analytical_deriv: float) -> dict:
    """
    Returns finite-difference errors and the best h for each method.
    """
    def sin(x):
        return np.sin(x)
    def exp(x):
        return np.exp(x)
    def sigmoid(x):
        return 1 / (1 + np.exp(-x))
    def x_cubed(x):
        return x*x*x

    def d_forward(x, h, func):
        return (func(x + h) - func(x)) / h

    def d_backward(x, h, func):
        return (func(x) - func(x - h)) / h

    def d_central(x, h, func):
        return (func(x + h) - func(x-h)) / (2*h)

    forward_errors = []
    backward_errors = []
    central_errors = []
    h_values = []
    for i in range(8):
        h = 1 / (10**(i+1))
        h_values.append(h)
        
        func = sin
        if f_name == "sin":
            func = sin
        elif f_name == "sigmoid":
            func = sigmoid
        elif f_name == "exp":
            func = exp
        elif f_name == "x_cubed":
            func = x_cubed
        
        forward_errors.append(np.abs(analytical_deriv - d_forward(x, h, func)))
        backward_errors.append(np.abs(analytical_deriv - d_backward(x, h, func)))
        central_errors.append(np.abs(analytical_deriv - d_central(x, h, func)))

    optimal_h_forward = h_values[np.argmin(np.array(forward_errors))]
    optimal_h_backward = h_values[np.argmin(np.array(backward_errors))]
    optimal_h_central = h_values[np.argmin(np.array(central_errors))]
    
    return {"h_values": h_values,
            "forward_errors": forward_errors,
            "backward_errors": backward_errors,
            "central_errors": central_errors,
            "optimal_h_forward": optimal_h_forward,
            "optimal_h_backward": optimal_h_backward,
            "optimal_h_central": optimal_h_central}