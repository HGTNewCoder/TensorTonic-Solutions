def lr_schedule_analysis(alpha_0: float, k: float) -> dict:
    """
    Returns the schedule limit and two convergence results.
    """
    sum_diverges = True
    sum_sq_converges = True
    limit = 0.0
    
    if (alpha_0 == 0):
        sum_diverges = False

    if (k == 0.0 and alpha_0 != 0):
        limit = alpha_0
        sum_sq_converges = False
    if (k == 0.0 and alpha_0 == 0.0):
        sum_sq_converges = True


    return {"limit": limit, "sum_diverges": sum_diverges, "sum_sq_converges": sum_sq_converges}