import numpy as np

def expected_value_x_squared(mu: float, sigma: float, n: int) -> dict:
    """
    Returns trapezoidal, Simpson, and analytical second moments.
    """
    analytical = mu**2 + sigma**2
    trapezoidal = 0.0
    simpsons = 0.0

    def func(x, mu, sigma):
        return x**2 * (1 / (sigma * np.sqrt(2*np.pi))) * np.exp(- (x - mu)**2 / (2*sigma**2))

    # Trapezoidal
    ## Formula (a + b) * h / 2
    
    # Simpsons
    ## Formula a * h
    
    x_list = np.linspace(mu - 5*sigma, mu + 5*sigma, n+1).tolist()
    h = 10 * sigma / n
    s_weight = [1]
    for i in range(n - 1):
        if i % 2 == 0:
            s_weight.append(4)
        else:
            s_weight.append(2)
    s_weight.append(1)
    
    for i in range(len(x_list) - 1):
        trapezoidal += (func(x_list[i], mu, sigma) + func(x_list[i+1], mu, sigma)) * h / 2

    for i in range(len(x_list)):
        simpsons += (h / 3)* (func(x_list[i], mu, sigma)*s_weight[i])
    
    
    
    return {"trapezoidal": trapezoidal, "simpsons": simpsons, "analytical": analytical}