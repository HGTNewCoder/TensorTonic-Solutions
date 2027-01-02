import numpy as np

def kl_divergence_analysis(P: list, Q: list, mu1: float, sigma1: float, mu2: float, sigma2: float, n: int) -> dict:
    """
    Returns discrete, numerical Gaussian, and analytical Gaussian KL values.
    """
    discrete_kl = 0.0
    numerical_kl = 0.0
    analytical_kl = 0.0

    # Discrete
    for i in range(len(P)):
        if P[i] != 0:
            discrete_kl += P[i] * np.log (P[i] / Q[i])
        else:
            discrete_kl += 0.0

    # Numerical
    s_weights = [1]
    for i in range(n-1):
        if i%2 == 0:
            s_weights.append(4)
        else:
            s_weights.append(2)
    s_weights.append(1)
    mu_min = min(mu1, mu2)
    mu_max = max(mu1, mu2)
    sigma_min = min(sigma1, sigma2)
    sigma_max = max(sigma1, sigma2)

    def gauss(x, mu, sigma):
        return (1 / (sigma*np.sqrt(2*np.pi))) * np.exp(-(x-mu)**2/(2*sigma**2))
    
    h = ((mu_max + 5*sigma_max) - (mu_min - 5*sigma_max)) / n
    x_list = np.linspace(mu_min - 5*sigma_max, mu_max + 5*sigma_max, n+1)
    
    for i in range(n+1):
        p = gauss(x_list[i], mu1, sigma1)
        q = gauss(x_list[i], mu2, sigma2)
        if p != 0:
            numerical_kl+=(h/3)*(p*np.log(p/q)*s_weights[i])
        else:
            numerical_kl+=0.0

    # Analytical
    analytical_kl += ((sigma1 / sigma2)**2 + ((mu1 - mu2)/sigma2)**2 - 1)/2 - np.log((sigma1 / sigma2))
    
    return {"discrete_kl": discrete_kl, "numerical_kl": numerical_kl, "analytical_kl": analytical_kl}