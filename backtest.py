import pandas as pd
import numpy as np
from strategy import compute_momentum, add_transaction_costs

def run_backtest(
    df: pd.DataFrame,
    lookback: int = 20,
    threshold: float = 0.002,
    cost_bps: float = 2.0,
    initial_capital: float = 100_000,
) -> pd.DataFrame:
    df = compute_momentum(df, lookback, threshold)
    df = add_transaction_costs(df, cost_bps)

    # bar return = price change each 15-min bar
    bar_return = df["close"].pct_change()

    # strategy return = position × bar return − cost
    df["strategy_return"] = (
        df["position"].shift(1) * bar_return - df["cost"]
    )
    df["buyhold_return"] = bar_return

    # equity curve = compounded returns × capital
    df["equity_curve"] = (
        initial_capital * (1 + df["strategy_return"]).cumprod()
    )
    df["buyhold_curve"] = (
        initial_capital * (1 + df["buyhold_return"]).cumprod()
    )

    # drawdown = how far below the peak
    peak = df["equity_curve"].cummax()
    df["drawdown"] = (df["equity_curve"] - peak) / peak

    return df.dropna()