import pandas as pd
import numpy as np

def compute_momentum(
    df: pd.DataFrame,
    lookback: int = 20,      # bars back to measure momentum
    threshold: float = 0.002 , # 0.2% move triggers signal
) -> pd.DataFrame:
    df = df.copy()
    # momentum = return over last N bars
    df["momentum"] = df["close"].pct_change(lookback)
    # generate signals: 1=long, -1=short, 0=flat
    df["signal"] = 0
    df.loc[df["momentum"] >  threshold, "signal"] =  1
    df.loc[df["momentum"] < -threshold, "signal"] = -1
    # hold position until opposite signal (forward fill)
    df["position"] = df["signal"].replace(0, np.nan).ffill().fillna(0)
    return df

def add_transaction_costs(
    df: pd.DataFrame,
    cost_bps: float = 5.0,  # 5 basis points per trade
) -> pd.DataFrame:
    cost = cost_bps / 10_000
    trades = df["position"].diff().abs()
    df["cost"] = trades * cost
    return df