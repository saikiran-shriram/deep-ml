import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)
    XT = X.T
    prod = XT@X
    inv = np.linalg.inv(prod)
    theta = inv@XT@y
    return theta