import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

BARS_PER_YEAR = 9750  # 15-min bars per year


def plot_results(
    df,
    metrics: dict,
    title: str = "Momentum Strategy Backtester — Nifty 50",
) -> go.Figure:

    fig = make_subplots(
        rows=3, cols=1,
        row_heights=[0.5, 0.25, 0.25],
        shared_xaxes=True,
        subplot_titles=(
            "Equity Curve vs Buy & Hold",
            "Drawdown %",
            "Rolling Sharpe Ratio (6-month window)",
        ),
        vertical_spacing=0.07,
    )

    # ── Row 1: Equity curve ───────────────────────────────
    fig.add_trace(go.Scatter(
        x=df.index, y=df["equity_curve"],
        name="Strategy",
        line=dict(color="#1D9E75", width=1.8),
        hovertemplate="₹%{y:,.0f}",
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df.index, y=df["buyhold_curve"],
        name="Buy & Hold",
        line=dict(color="#378ADD", width=1.2, dash="dash"),
        hovertemplate="₹%{y:,.0f}",
    ), row=1, col=1)

    # ── Row 2: Drawdown ───────────────────────────────────
    fig.add_trace(go.Scatter(
        x=df.index, y=df["drawdown"] * 100,
        fill="tozeroy",
        name="Drawdown %",
        line=dict(color="#D85A30", width=1),
        fillcolor="rgba(216,90,48,0.15)",
        hovertemplate="%{y:.2f}%",
    ), row=2, col=1)

    fig.add_hline(
        y=0, row=2, col=1,
        line_color="gray", line_width=0.5,
    )

    # ── Row 3: Rolling Sharpe ─────────────────────────────
    window = 650  # ~6 months of 15-min bars
    roll_mean   = df["strategy_return"].rolling(window).mean()
    roll_std    = df["strategy_return"].rolling(window).std()
    roll_sharpe = (roll_mean / roll_std) * np.sqrt(BARS_PER_YEAR)

    fig.add_trace(go.Scatter(
        x=df.index, y=roll_sharpe,
        name="Rolling Sharpe",
        line=dict(color="#534AB7", width=1.2),
        hovertemplate="Sharpe: %{y:.2f}",
    ), row=3, col=1)

    fig.add_hline(
        y=1.0, row=3, col=1,
        line_dash="dot", line_color="#1D9E75",
        annotation_text="Sharpe = 1.0",
        annotation_font_size=10,
    )
    fig.add_hline(
        y=0, row=3, col=1,
        line_color="gray", line_width=0.5,
    )

    # ── Metrics annotation box ────────────────────────────
    lines = [
        f"<b>Sharpe Ratio</b>      {metrics.get('sharpe_ratio', '-')}",
        f"<b>CAGR</b>              {metrics.get('cagr_pct', '-')}%",
        f"<b>Ann. Return</b>       {metrics.get('ann_return_pct', '-')}%",
        f"<b>Max Drawdown</b>      {metrics.get('max_drawdown_pct', '-')}%",
        f"<b>Win Rate</b>          {metrics.get('win_rate_pct', '-')}%",
        f"<b>Trades</b>            {metrics.get('n_trades', '-')}",
        f"<b>Final Equity</b>      ₹{metrics.get('final_equity', '-'):,}",
    ]

    fig.add_annotation(
        text="<br>".join(lines),
        xref="paper", yref="paper",
        x=0.01, y=0.97,
        showarrow=False,
        align="left",
        bgcolor="rgba(255,255,255,0.85)",
        bordercolor="#cccccc",
        borderwidth=0.5,
        font=dict(size=11, family="monospace"),
        xanchor="left",
        yanchor="top",
    )

    # ── Layout ────────────────────────────────────────────
    fig.update_layout(
        title=dict(text=title, font=dict(size=16)),
        height=820,
        template="plotly_white",
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0,
        ),
        margin=dict(l=60, r=40, t=80, b=40),
    )

    fig.update_yaxes(title_text="Portfolio Value (₹)", row=1, col=1)
    fig.update_yaxes(title_text="Drawdown (%)", row=2, col=1)
    fig.update_yaxes(title_text="Sharpe",        row=3, col=1)

    fig.write_html("backtest_results.html")
    print("✅ Saved: backtest_results.html")
    return fig