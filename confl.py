import argparse
import numpy as np
from qss_backtest import (
    DEFAULT_DATA_DIR, load, resolve_markets, select_split,
    refined_signals, ultimate_signals, build_trades,
)

ap = argparse.ArgumentParser(description="Test Refined signals confirmed by Ultimate setups.")
ap.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing market CSVs.")
ap.add_argument("--markets", default="US30,SPX500", help="Comma-separated market names or ALL.")
ap.add_argument("--split", choices=["train", "holdout", "all"], default="train", help="Data split (default: train = 2024-2025).")
ap.add_argument("--windows", default="6,12", help="Comma-separated confirmation lookback windows in bars.")
args = ap.parse_args()

market_map = resolve_markets(args.markets, data_dir=args.data_dir)
windows = [int(w.strip()) for w in args.windows.split(",") if w.strip()]

for mk, path in market_map.items():
    df = select_split(load(path), split=args.split)
    tR, _ = refined_signals(df); tU, _ = ultimate_signals(df)
    sr, su = tR.sig.to_numpy(), tU.sig.to_numpy()
    for win in windows:
        # Refined signal confirmed by an Ultimate setup, same side, within the last `win` bars (incl. same bar)
        conf = np.zeros(len(df), dtype=np.int8)
        for i in np.flatnonzero(sr != 0):
            if (su[max(0, i - win): i + 1] == sr[i]).any(): conf[i] = sr[i]
        t = tR.copy(); t["sig"] = conf
        out = []
        for k in [1.5, 2.5]:
            tr = build_trades(df, t, tp1=k, tp2=k)
            wr = 100 * tr.tp1_win.mean() if len(tr) else 0.0
            out.append(f"TP {k}R: n={len(tr)} win {wr:.1f}% (BE {100/(1+k):.1f}%)")
        print(f"{mk} (split={args.split})", f"window={win}", " | ".join(out))
