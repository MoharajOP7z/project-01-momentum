import numpy as np

BARS_PER_YEAR_15MIN = 375 * 26  # ~9750 per year
# BARS_PER_YEAR_5MIN = 375 * 75  

def compute_metrics(df) -> dict:
    r       = df["strategy_return"].dropna()
    ann_ret = r.mean() * BARS_PER_YEAR_15MIN
    ann_vol = r.std()  * np.sqrt(BARS_PER_YEAR_15MIN)
    sharpe  = ann_ret / ann_vol if ann_vol > 0 else 0
    years   = len(df) / BARS_PER_YEAR_15MIN
    cagr    = (
        df["equity_curve"].iloc[-1]
        / df["equity_curve"].iloc[0]
    ) ** (1/years) - 1
    max_dd  = df["drawdown"].min()
    win_rate= (r > 0).sum() / len(r)
    n_trades= df["position"].diff().abs().sum() / 2
    return {
        "sharpe_ratio":     round(sharpe, 3),
        "cagr_pct":         round(cagr * 100, 2),
        "max_drawdown_pct": round(max_dd * 100, 2),
        "ann_return_pct":   round(ann_ret * 100, 2),
        "win_rate_pct":     round(win_rate * 100, 2),
        "n_trades":         int(n_trades),
        "final_equity":     round(df["equity_curve"].iloc[-1], 2),
    }