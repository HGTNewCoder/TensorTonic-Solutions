import numpy as np

def activation_continuity_analysis(x: list) -> dict:
    """
    Returns points flagged by the one-sided slope test for three activations.
    """
    epsilon = 0.00001
    h = 0.0000001
    
    def relu(i):
        if (i >= 0):
            return np.float64(i)
        else:
            return np.float64(0)
        
    def leaky_relu(i):
        if (i >= 0):
            return np.float64(i)
        else:
            return np.float64(0.01*i)
    def gelu(i):
        u = np.sqrt(2/np.pi) * (i + 0.044715*i*i*i)
        return (i/2) * (1 + np.tanh(u))

    relu_out = []
    leaky_relu_out = []
    gelu_out = []
    
    for value in x:
        
        relu_s_left = (relu(value) - relu(value-h))/h
        leaky_relu_s_left = (leaky_relu(value) - leaky_relu(value-h))/h
        gelu_s_left = (gelu(value) - gelu(value-h))/h
    
        relu_s_right = (relu(value+h) - relu(value))/h
        leaky_relu_s_right = (leaky_relu(value+h) - leaky_relu(value))/h
        gelu_s_right = (gelu(value+h) - gelu(value))/h
    
        if abs(relu_s_right - relu_s_left) >= epsilon:
            relu_out.append(value)
        else:
            pass
            
        if abs(leaky_relu_s_right - leaky_relu_s_left) >= epsilon:
            leaky_relu_out.append(value)
        else:
            pass
            
        if abs(gelu_s_right - gelu_s_left) >= epsilon:
            gelu_out.append(value)
        else:
            pass

    return({"relu": relu_out, "leaky_relu": leaky_relu_out, "gelu": gelu_out})