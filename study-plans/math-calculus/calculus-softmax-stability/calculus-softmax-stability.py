import numpy as np

def softmax_stability_analysis(z: list) -> dict:
    """
    Returns direct and stable softmax results with an issue flag.
    """
    z = np.array(z, dtype=np.float64)

    def softmax(x):
        exp_x = np.exp(x)
        return np.divide(exp_x, np.sum(exp_x))

    def stable_softmax(x):
        exp_x = np.exp(x - np.max(x))
        return np.divide(exp_x, np.sum(exp_x))

    naive_res = softmax(z)
    stable_res = stable_softmax(z)

    naive_has_issues = bool(
        np.isnan(naive_res).any()
        or np.isinf(naive_res).any()
        or abs(np.sum(naive_res) - 1.0) > 1e-6
    )

    return {
        "naive": naive_res,
        "stable": stable_res,
        "naive_has_issues": naive_has_issues,
    }