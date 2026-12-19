import numpy as np


def check_fit(X, y, w_hat, w_true):
    max_error = float(np.max(np.abs(w_hat - w_true)))
    residual = X @ w_hat - y
    mse = float((residual ** 2).mean().compute())
    return max_error, mse


def check_fit(X, y, w_hat, w_true):
    raise NotImplementedError("Complete check_fit")
