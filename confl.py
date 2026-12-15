import sys, numpy as np, pandas as pd
from qss_backtest import *
for path in ["data_us30.csv", "data_spx.csv"]:
    df = load(path); tR,_ = refined_signals(df); tU,_ = ultimate_signals(df)
    sr, su = tR.sig.to_numpy(), tU.sig.to_numpy()
    for win in [6, 12]:
        # Refined signal confirmed by an Ultimate setup, same side, within the last `win` bars (incl. same bar)
        conf = np.zeros(len(df), dtype=np.int8)
        for i in np.flatnonzero(sr != 0):
            if (su[max(0, i - win): i + 1] == sr[i]).any(): conf[i] = sr[i]
        t = tR.copy(); t["sig"] = conf
        out = []
        for k in [1.5, 2.5]:
            tr = build_trades(df, t, tp1=k, tp2=k)
            out.append(f"TP {k}R: n={len(tr)} win {100*tr.tp1_win.mean():.1f}% (BE {100/(1+k):.1f}%)")
        print(path, f"window={win}", " | ".join(out))
