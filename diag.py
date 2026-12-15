import numpy as np, pandas as pd
from qss_backtest import *
df = load("data_us30.csv")
tR,_ = refined_signals(df); tU,_ = ultimate_signals(df)

def winrate_at(t, k):
    tr = build_trades(df, t, tp1=k, tp2=k)
    return len(tr), 100*tr.tp1_win.mean()

print("Win rate of reaching k*R before SL (break-even = 1/(1+k))")
rng = np.random.default_rng(1)
# control: random entries with the SAME stop geometry (2 ATR-ish) as Refined, same count, random side
atr = tR.atr.to_numpy(); n = len(df)
cand = np.arange(200, n-3000)
pick = np.sort(rng.choice(cand, 1900, replace=False))
sig = np.zeros(n, dtype=np.int8); sig[pick] = rng.choice([1,-1], len(pick))
c = df.close.to_numpy()
ctl = pd.DataFrame({"sig": sig, "sl_long": c-2*atr, "sl_short": c+2*atr, "atr": atr}, index=df.index)
print(f"{'k':>4} {'BE%':>6} | {'Refined':>14} | {'Ultimate':>14} | {'Random ctl':>14}")
for k in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
    r = winrate_at(tR,k); u = winrate_at(tU,k); x = winrate_at(ctl,k)
    print(f"{k:>4} {100/(1+k):>6.1f} | {r[1]:>6.1f}% (n={r[0]}) | {u[1]:>6.1f}% (n={u[0]}) | {x[1]:>6.1f}% (n={x[0]})")

# Next-bar-open entry sensitivity for Refined at TP1/TP2
trR = build_trades(df, tR)
print("\nStop size (pts): Refined median", round(trR.risk_pts.median()), " p90", round(trR.risk_pts.quantile(.9)))
print("Signals per month (Refined):", round(len(trR)/ (len(df)/ (12*24*21)),1))
