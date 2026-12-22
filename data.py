import dask.array as da
import numpy as np


def make_data(n_rows, n_features, chunk_rows):
    w_true = np.linspace(-2.0, 2.0, n_features)
    rng_x = da.random.default_rng(42)
    rng_noise = da.random.default_rng(99)

    X = rng_x.standard_normal(
        size=(n_rows, n_features), chunks=(chunk_rows, n_features)
    )
    noise = 0.05 * rng_noise.standard_normal(size=(n_rows,), chunks=(chunk_rows,))
    y = X @ w_true + noise
    return X, y, w_true
