# Large Datasets Homework

Out-of-core linear regression with Dask.

```bash
python -m pip install -r requirements.txt
python lab_starter.py
```

The default run uses 10 million rows, 20 features, 100,000 rows per chunk, and 2 workers. The script prints the peak RSS, elapsed time, maximum weight error, and MSE.

```bash
python lab_starter.py --chunk-rows 1000 --workers 1
```

[Benchmark results](REPORT.md)
