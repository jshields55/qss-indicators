import argparse
import numpy as np, pandas as pd
from qss_backtest import (
    DEFAULT_DATA_DIR, BASELINE_6_MARKETS, load, resolve_markets, resolve_vix,
    select_split, vix_flags, refined_signals, ultimate_signals, build_trades,
)

ap = argparse.ArgumentParser(description="Test QSS Refined & Ultimate with VIX filter on/off across markets.")
ap.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing market CSVs and vix_daily.csv.")
ap.add_argument("--markets", default=",".join(BASELINE_6_MARKETS), help="Comma-separated market names or ALL.")
ap.add_argument("--vix-path", default=None, help="Optional explicit path to vix_daily.csv.")
ap.add_argument("--split", choices=["train", "holdout", "all"], default="train", help="Data split (default: train = 2024-2025).")
ap.add_argument("--out", default="vix_results.csv", help="Output CSV path.")
args = ap.parse_args()

DATA = resolve_markets(args.markets, data_dir=args.data_dir)
VIX_PATH = resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path)

def in_window(idx, a, b):
    ny = idx.tz_convert("America/New_York"); hm = ny.hour*100 + ny.minute
    return (hm >= a) & (hm < b)
rows = []
for mk, path in DATA.items():
    df = select_split(load(path), split=args.split)
    vx = vix_flags(df, VIX_PATH)
    avg = df.volume.rolling(20).mean(); rvol = (df.volume/avg).where(avg>0, 0.0).to_numpy()
    first2h = in_window(df.index, 930, 1130) | in_window(df.index, 1900, 2100)
    for mname, fn in [("Refined", refined_signals), ("Ultimate", ultimate_signals)]:
        for vname, v in [("VIX off", None), ("VIX on (daily)", vx)]:
            t,_ = fn(df, vix=v)
            for sname, mask in [("all signals", np.ones(len(df), bool)), ("first 2h + RVOL>=1.5", first2h & (rvol>=1.5))]:
                tt = t.copy(); tt["sig"] = np.where(mask, t.sig, 0)
                for k in (1.5, 2.5):
                    tr = build_trades(df, tt, tp1=k, tp2=k)
                    if tr.empty: continue
                    rows.append(dict(market=mk, model=mname, vix=vname, sel=sname, k=k, n=len(tr), wins=int(tr.tp1_win.sum()),
                                     longs=int((tr.side==1).sum()), shorts=int((tr.side==-1).sum())))
R = pd.DataFrame(rows); R.to_csv(args.out, index=False)
g = R.groupby(["model","sel","vix","k"]).agg(n=("n","sum"), wins=("wins","sum"), longs=("longs","sum"), shorts=("shorts","sum")).reset_index()
g["win%"] = (100*g.wins/g.n).round(1); g["BE%"] = (100/(1+g.k)).round(1); g["edge"] = (g["win%"]-g["BE%"]).round(1)
g["se"] = (100*np.sqrt(g["BE%"]/100*(1-g["BE%"]/100)/g.n)).round(1)
g["avgR"] = (g["win%"]/100*g.k - (1-g["win%"]/100)).round(3)
print(f"POOLED across {', '.join(DATA.keys())} (split={args.split})")
print(g.sort_values(["model","sel","k","vix"]).drop(columns="wins").to_string(index=False))
x = R[(R.k==1.5)&(R.sel=="all signals")].assign(win=lambda d:(100*d.wins/d.n).round(1))
print("\nPer market, all signals, TP 1.5R (BE 40.0%)")
print(x.pivot_table(index=["market","model"], columns="vix", values=["win","n"]).to_string())
