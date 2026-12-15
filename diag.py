import argparse
import numpy as np, pandas as pd
from qss_backtest import (
    DEFAULT_DATA_DIR, load, resolve_markets, select_split,
    refined_signals, ultimate_signals, build_trades,
)

ap = argparse.ArgumentParser(description="QSS win-rate diagnostic vs random control.")
ap.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing market CSVs.")
ap.add_argument("--markets", default="US30", help="Comma-separated market names or ALL (default: US30).")
ap.add_argument("--split", choices=["train", "holdout", "all"], default="train", help="Data split (default: train = 2024-2025).")
ap.add_argument("--seed", type=int, default=1, help="RNG seed for random-entry control.")
args = ap.parse_args()

market_map = resolve_markets(args.markets, data_dir=args.data_dir)
rng = np.random.default_rng(args.seed)

for mk, path in market_map.items():
    df = select_split(load(path), split=args.split)
    tR, _ = refined_signals(df); tU, _ = ultimate_signals(df)

    def winrate_at(t, k):
        tr = build_trades(df, t, tp1=k, tp2=k)
        return len(tr), (100 * tr.tp1_win.mean() if len(tr) else 0.0)

    print(f"\n=== {mk} (split={args.split}, bars={len(df)}) ===")
    print("Win rate of reaching k*R before SL (break-even = 1/(1+k))")
    # control: random entries with the SAME stop geometry (2 ATR-ish) as Refined, same count, random side
    atr = tR.atr.to_numpy(); n = len(df)
    cand = np.arange(200, max(201, n - 3000))
    n_ctl = min(int((tR["sig"] != 0).sum()), len(cand))
    pick = np.sort(rng.choice(cand, n_ctl, replace=False))
    sig = np.zeros(n, dtype=np.int8); sig[pick] = rng.choice([1, -1], len(pick))
    c = df.close.to_numpy()
    ctl = pd.DataFrame({"sig": sig, "sl_long": c - 2 * atr, "sl_short": c + 2 * atr, "atr": atr}, index=df.index)
    print(f"{'k':>4} {'BE%':>6} | {'Refined':>14} | {'Ultimate':>14} | {'Random ctl':>14}")
    for k in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        r = winrate_at(tR, k); u = winrate_at(tU, k); x = winrate_at(ctl, k)
        print(f"{k:>4} {100/(1+k):>6.1f} | {r[1]:>6.1f}% (n={r[0]}) | {u[1]:>6.1f}% (n={u[0]}) | {x[1]:>6.1f}% (n={x[0]})")

    trR = build_trades(df, tR)
    if not trR.empty:
        med, p90 = trR.risk_pts.median(), trR.risk_pts.quantile(.9)
        fmt = (lambda v: f"{v:.5f}") if med < 1 else ((lambda v: f"{v:.2f}") if med < 100 else (lambda v: f"{round(v)}"))
        print(f"\nStop size (pts): Refined median {fmt(med)}  p90 {fmt(p90)}")
        print("Signals per month (Refined):", round(len(trR) / (len(df) / (12 * 24 * 21)), 1))
