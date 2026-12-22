# Large Datasets Homework

MohammadJavad Norouzi, Hamed Zahraei Ramazani, Aland Arif and Wenyuan Huang

## Method

We generated a 10,000,000 × 20 matrix in row chunks with Dask. We set `y = X @ w_true + noise`, with Gaussian noise of standard deviation 0.05. The seeds for the matrix and noise were 42 and 99. Dask computed `X.T @ X` and `X.T @ y` together, and NumPy solved the resulting 20 × 20 system. We checked the maximum absolute weight error and the mean squared error (MSE).

We used a Microsoft Surface Laptop Studio 2 (Intel Core i7-13800H, 14 cores) with Windows 11 Pro, Python 3.14, NumPy 2.5.5, Dask 2026.11.0 and psutil 7.2.2. Each configuration ran once in a fresh Python process using Dask's threaded scheduler. The measured time covers data setup, fitting and the error checks. Peak RSS is the total resident memory reported by the monitor in MiB. The budget was 350 MiB.

## Results

The 50,000-row check completed with an MSE of 0.002500. In the full runs below, all nine configurations gave a maximum weight error below `1e-4` and an MSE close to the expected noise variance of 0.0025.

| Rows per chunk | Workers | Time (s) | Peak RSS (MiB) | Max weight error | MSE | Within budget |
| ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 1,000 | 1 | 40.26 | 441.1 | 3.064280e-05 | 0.002501 | No |
| 1,000 | 2 | 43.99 | 431.0 | 3.064280e-05 | 0.002501 | No |
| 1,000 | 8 | 37.36 | 443.1 | 3.064280e-05 | 0.002501 | No |
| 100,000 | 1 | 4.74 | 71.3 | 4.326745e-05 | 0.002498 | Yes |
| 100,000 | 2 | 3.14 | 88.0 | 4.326745e-05 | 0.002498 | Yes |
| 100,000 | 8 | 1.62 | 185.7 | 4.326745e-05 | 0.002498 | Yes |
| 2,500,000 | 1 | 4.08 | 1669.2 | 4.317324e-05 | 0.002499 | No |
| 2,500,000 | 2 | 2.47 | 1688.5 | 4.317324e-05 | 0.002499 | No |
| 2,500,000 | 8 | 1.68 | 1822.8 | 4.317324e-05 | 0.002499 | No |

## Discussion

The 100,000-row chunks were the only size that met the memory limit at all three worker counts. Going from one to eight workers cut the time from 4.74 s to 1.62 s and increased peak RSS from 71.3 to 185.7 MiB. That is a 2.93× speedup for this chunk size.

With 1,000-row chunks, Dask had 10,000 row chunks to manage. The extra scheduling and task bookkeeping likely contributed to the longer times and higher memory use. A 2,500,000-row chunk of the matrix uses about 381.5 MiB by itself in double precision, already above the budget. Dask can keep all four chunks in memory during the fit, even with one worker. Peak RSS fell from 1,822.8 MiB with eight workers to 1,669.2 MiB with one worker. All three configurations at this chunk size exceeded the budget.

The fastest run within the budget used **100,000 rows per chunk and 8 workers**. It finished in **1.62 s** with a peak RSS of **185.7 MiB** and an MSE of **0.002498**.

## Reproduce the selected run

From the repository folder, run these commands in the Python environment for this homework.

```bash
python -m pip install -r requirements.txt
python lab_starter.py --chunk-rows 100000 --workers 8
```
