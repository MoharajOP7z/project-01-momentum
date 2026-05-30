from data_loader import load_data
from backtest    import run_backtest
from metrics     import compute_metrics
from visualise   import plot_results

df_raw = load_data("2019-01-01", "2025-12-31", freq="15min")

results = run_backtest(
    df_raw,
    lookback=14,
    threshold=0.003,
    cost_bps=2.0,
    initial_capital=100_000,
)

m = compute_metrics(results)
print("\n=== BACKTEST RESULTS ===")
for k, v in m.items():
    print(f"  {k:<22} {v}")

fig = plot_results(results, m)
print("\nDone! Open backtest_results.html")