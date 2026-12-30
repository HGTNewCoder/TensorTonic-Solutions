import numpy as np

def subgradient_analysis(x_points: list, w_init: float, lr: float, n_iters: int) -> dict:
    """
    Returns selected subgradients and the descent trajectory.
    """
    w_trajectory = [w_init]
    abs_subgrad = []
    relu_subgrad = []
    x_points = np.array(x_points, dtype = np.float64)
    
    def abs_g_t(z):
        return np.sign(z)
    
    def relu_g_t(z):
        if (z > 0):
            return 1
        else:
            return 0
    def descent_g_t(z):
        return np.sign(z - 3) + z
            
    # Vectorize
    abs_g_t = np.vectorize(abs_g_t)
    relu_g_t = np.vectorize(relu_g_t)
    # descent_g_t = np.vectorize(descent_g_t)
    
    abs_subgrad = abs_g_t(x_points).tolist()
    relu_subgrad = relu_g_t(x_points).tolist()
    
    for i in range(n_iters):
        w_init = w_init - lr * descent_g_t(w_init)
        w_trajectory.append(w_init)
    
    w_final = w_trajectory[-1]
    return {"abs_subgrad": abs_subgrad, "relu_subgrad": relu_subgrad, "w_trajectory": w_trajectory, "w_final": w_final}