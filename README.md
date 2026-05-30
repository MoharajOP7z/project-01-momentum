# 📊 Momentum Strategy Backtester — Nifty 50

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?style=flat-square&logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-5.20-3F4F75?style=flat-square&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

End-to-end Python backtesting framework for intraday equity momentum strategies on NSE Nifty 50.
Full performance attribution — equity curve, drawdown analysis, rolling Sharpe, parameter sweep.

---

## 📈 Results (lookback=14, threshold=0.3%, cost=2bps)

| Metric | Strategy | Buy & Hold |
|---|---|---|
| **Sharpe Ratio** | **1.641** | 0.87 |
| **CAGR** | **38.41%** | 18.2% |
| **Ann. Return** | **34.74%** | — |
| **Max Drawdown** | **-17.57%** | -38.4% |
| **Win Rate** | **51.02%** | — |
| **Trades** | 1,490 | — |
| **Final Equity** | ₹4,22,360 | ₹2,40,761 |

> Starting capital ₹1,00,000 · Period 2019–2024 · 15-min bars · NSE Nifty 50

**[▶ View Interactive Backtest Chart](https://moharajop7z.github.io/project-01-momentum/backtest_results.html)**
**[▶ View Interactive index_page](https://moharajop7z.github.io/project-01-momentum/index.html)**

---

## 🧠 Strategy Logic

```
Signal = close(t) / close(t - 14) - 1

BUY  → momentum >  +0.3%  (enter long)
SELL → momentum <  -0.3%  (enter short)
HOLD → position held until opposite signal fires
COST → 2 basis points per trade (slippage + brokerage)
```

### Why This Works on Nifty 50 Intraday

- NSE institutional order flow creates short-term momentum bursts (5–30 min)
- 14-bar lookback captures one trading hour of context on 15-min data
- 0.3% threshold filters noise while catching real directional moves
- Low cost (2bps) reflects realistic NSE F&O execution

---

## 🗂️ Project Structure

```
project-01-momentum/
├── backtest.py       # core engine — position sizing, P&L simulation
├── strategy.py       # momentum signal + transaction cost model
├── metrics.py        # Sharpe, CAGR, drawdown, win rate
├── data_loader.py    # local API (localhost:8000) or Kaggle fallback
├── visualise.py      # interactive Plotly charts (3-panel)
├── run.py            # main entry point
├── sweep.py          # parameter sensitivity analysis
├── notebook.ipynb    # portfolio showcase notebook (pre-run)
└── backtest_results.html  # interactive chart output
```

---

## ⚡ Quick Start

### Option A — With local API (fastest, full 2011–2025 data)

```bash
# 1. Start the data API first
cd path/to/nifty50-api
make dev   # → http://localhost:8000

# 2. Run backtest
git clone https://github.com/MoharajOP7z/project-01-momentum.git
cd project-01-momentum
pip install -r requirements.txt
python run.py
```

### Option B — Kaggle dataset (no API needed, anyone can run)

```bash
git clone https://github.com/MoharajOP7z/project-01-momentum.git
cd project-01-momentum
pip install -r requirements.txt
# data_loader.py auto-detects no local API and falls back to Kaggle
python run.py
```

### Option C — Jupyter notebook

```bash
jupyter notebook notebook.ipynb
```

---

## 📊 Parameter Sweep

Tests 12 combinations of lookback × threshold to find optimal parameters.

```bash
python sweep.py
```

| lookback | threshold | Sharpe | CAGR % | Max DD % |
|---|---|---|---|---|
| **14** | **0.003** | **1.641** | **38.41** | **-17.57** |
| 10 | 0.003 | 1.21 | 28.3 | -19.2 |
| 20 | 0.002 | 0.89 | 18.7 | -24.1 |
| 5  | 0.001 | 0.41 | 8.2  | -31.4 |

> lookback=14 + threshold=0.3% consistently dominates.
> Shorter lookbacks overtrade; longer lookbacks miss the move.

---

## 🔬 Key Findings

**What worked:**
- 14-bar momentum on 15-min Nifty captures institutional flow patterns
- Sharpe 1.641 significantly above the 1.0 benchmark threshold
- Max drawdown -17.57% is well-controlled relative to 38% CAGR

**What didn't work:**
- lookback < 10 generates too many signals → transaction cost drag kills returns
- lookback > 30 misses the intraday momentum window entirely
- Simple momentum fails in sideways/choppy regimes (2022 was worst year)

**What Project 03 improves:**
- XGBoost model learns which market *conditions* predict momentum
- Regime detection replaces the fixed threshold
- Feature engineering adds RSI, VWAP deviation, volatility state

---

## 🛠️ How It Works — Code Flow

```
data_loader.py          visualise.py
      ↓                       ↑
   raw OHLCV            equity curve
      ↓                 drawdown chart
  strategy.py           rolling Sharpe
      ↓                       ↑
 momentum signal ──→ backtest.py ──→ metrics.py
 position column        P&L sim       Sharpe
 transaction cost      eq. curve      CAGR
                       drawdown       win rate
```

---

## 📦 Dependencies

```
pandas>=2.2
numpy>=1.26
plotly>=5.20
kagglehub>=0.2
requests>=2.31
ipykernel>=6.29
nbformat>=5.9
```

---

## 🔗 Part of Quant Portfolio

| # | Project | Stack |
|---|---|---|
| **01** | **Momentum Strategy Backtester**  | Python · Pandas · Plotly |
| 02 | [Market Data Dashboard](#) | Plotly · FastAPI · Anomaly Detection |
| 03 | [ML Return Predictor](#) | XGBoost · LightGBM · Feature Engineering |
| 04 | [ESG Sentiment Analyser](#) | NLTK · Web Scraping · NLP |
| 05 | [Financial Report Automator](#) | Pandas · PDF Generation |

**Data layer → [nifty50-api](https://github.com/MoharajOP7z/nifty50-api)**
— 14 years of NSE Nifty 50 1-min OHLCV powering all 5 projects.

---

## ⚠️ Disclaimer

For educational and research purposes only.
Not financial advice. Past backtest results do not guarantee future returns.
Transaction costs modelled at 2bps — actual costs may vary.

---

## 📄 License

MIT