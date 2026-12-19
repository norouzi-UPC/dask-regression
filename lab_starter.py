import dask
import numpy as np


def fit_weights(X, y):
    G_lazy = X.T @ X
    c_lazy = X.T @ y
    G, c = dask.compute(G_lazy, c_lazy)
    return np.linalg.solve(G, c)
