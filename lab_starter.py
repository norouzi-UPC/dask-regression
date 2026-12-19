import os

for name in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[name] = "1"

import argparse

import dask

from checks import check_fit
from data import make_data
from fit import fit_weights
from mem_guard import PeakMemoryMonitor

N_ROWS = 10_000_000
N_FEATURES = 20
MEMORY_LIMIT = 350.0


def main():
    parser = argparse.ArgumentParser(description="Linear regression with Dask")
    parser.add_argument("--rows", type=int, default=N_ROWS)
    parser.add_argument("--chunk-rows", type=int, default=100_000)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    if args.rows < N_FEATURES or args.chunk_rows < 1 or args.workers < 1:
        parser.error("Use at least 20 rows and positive chunk and worker counts.")

    print(f"Dataset: {args.rows:,} rows, {N_FEATURES} features", flush=True)
    print(f"Chunk rows: {args.chunk_rows:,} | Workers: {args.workers}", flush=True)

    with PeakMemoryMonitor(limit_mb=MEMORY_LIMIT) as monitor:
        with dask.config.set(scheduler="threads", num_workers=args.workers):
            X, y, w_true = make_data(args.rows, N_FEATURES, args.chunk_rows)
            w_hat = fit_weights(X, y)
            max_error, mse = check_fit(X, y, w_hat, w_true)

    print(monitor.summary())
    print(f"Max weight error: {max_error:.6e}")
    print(f"MSE: {mse:.6f} (expected about 0.0025)")
    if args.rows == N_ROWS:
        status = "PASS" if max_error < 1e-4 else "FAIL"
        print(f"[{status}] Max weight error < 1e-4")


if __name__ == "__main__":
    main()
