import numpy as np

def loss_curvature_analysis(y_hat: list, y: list, delta: float) -> dict:
    """
    Returns first and second derivatives for three losses.
    """
    y_hat = np.array(y_hat, dtype = np.float64)
    y = np.array(y, dtype = np.float64)

    def d_mse(y_hat, y):
        dL = 2*(y_hat - y)
        d2L = np.full(y_hat.shape, 2.0)
        return {"dL": dL.tolist(), "d2L": d2L.tolist()}

    def d_ce(y_hat, y):
        dL = (y_hat - y)/(y_hat*(1-y_hat))
        d2L = dL*dL
        return {"dL": dL.tolist(), "d2L": d2L.tolist()}

    def d_huber(y_hat, y, delta):
        r = np.asarray(y_hat) - np.asarray(y)
        cond = np.abs(r) <= delta
    
        dL = np.where(cond, r, delta * np.sign(r))
        d2L = np.where(cond, 1.0, 0.0)
    
        return {"dL": dL, "d2L": d2L}
    
    mse_dict = d_mse(y_hat, y)
    ce_dict = d_ce(y_hat, y)
    huber_dict = d_huber(y_hat, y, delta)
    
    answer = {
        "mse": mse_dict,
        "ce": ce_dict,
        "huber": huber_dict
    }
    return answer