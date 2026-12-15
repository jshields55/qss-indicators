import argparse
import numpy as np, pandas as pd
from qss_backtest import (
    DEFAULT_DATA_DIR, load, resolve_markets, select_split,
    refined_signals, ultimate_signals, build_trades,
)

ap = argparse.ArgumentParser(description="Test QSS session windows and RVOL filters.")
ap.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing market CSVs.")
ap.add_argument("--markets", default="US30,SPX500,NAS100,XAUUSD", help="Comma-separated market names or ALL.")
ap.add_argument("--split", choices=["train", "holdout", "all"], default="train", help="Data split (default: train = 2024-2025).")
ap.add_argument("--out", default="session_results.csv", help="Output CSV path.")
args = ap.parse_args()

DATA = resolve_markets(args.markets, data_dir=args.data_dir)
WINDOWS = {  # (start_hhmm, end_hhmm) in New York time, on bar open
    "NY 9:30-11:30": (930, 1130),
    "NY 8:00-10:00": (800, 1000),
    "Asia 19:00-21:00": (1900, 2100),
}
def in_window(idx, a, b):
    ny = idx.tz_convert("America/New_York"); hm = ny.hour * 100 + ny.minute
    return (hm >= a) & (hm < b)

rows = []
for mk, path in DATA.items():
    df = select_split(load(path), split=args.split)
    avg = df.volume.rolling(20).mean(); rvol = (df.volume / avg).where(avg > 0, 0.0)
    for mname, fn in [("Refined", refined_signals), ("Ultimate", ultimate_signals)]:
        t, _ = fn(df)
        variants = {"all signals": np.ones(len(df), bool)}
        for wn, (a, b) in WINDOWS.items():
            m = in_window(df.index, a, b)
            variants[wn] = m
        ny_open = in_window(df.index, 930, 1130); asia_open = in_window(df.index, 1900, 2100)
        variants["first 2h NY or Asia"] = ny_open | asia_open
        variants["first 2h + RVOL>=1.5"] = (ny_open | asia_open) & (rvol.to_numpy() >= 1.5)
        variants["all hours + RVOL>=1.5"] = (rvol.to_numpy() >= 1.5)
        for vn, mask in variants.items():
            tt = t.copy(); tt["sig"] = np.where(mask, t.sig, 0)
            for k in (1.5, 2.5):
                tr = build_trades(df, tt, tp1=k, tp2=k)
                if len(tr) == 0: continue
                for yr, g in [("all", tr)] + [(int(y), tr[tr.year == y]) for y in sorted(tr.year.unique())]:
                    rows.append(dict(market=mk, model=mname, variant=vn, k=k, year=yr, n=len(g), wins=int(g.tp1_win.sum())))
R = pd.DataFrame(rows)
R.to_csv(args.out, index=False)

def show(df_, title):
    g = df_.groupby(["model", "variant", "k"]).agg(n=("n", "sum"), wins=("wins", "sum")).reset_index()
    g["win%"] = (100 * g.wins / g.n).round(1); g["BE%"] = (100 / (1 + g.k)).round(1)
    g["edge_pts"] = (g["win%"] - g["BE%"]).round(1)
    g["se"] = (100 * np.sqrt((g["BE%"] / 100) * (1 - g["BE%"] / 100) / g.n)).round(1)
    print("\n" + title); print(g.sort_values(["model", "k", "variant"]).to_string(index=False))
show(R[R.year == "all"], f"POOLED across {', '.join(DATA.keys())} (split={args.split})")
for mk in DATA:
    x = R[(R.year == "all") & (R.market == mk) & (R.k == 1.5) & R.variant.isin(["all signals", "first 2h NY or Asia", "first 2h + RVOL>=1.5"])]
    x = x.assign(win=(100 * x.wins / x.n).round(1))[["market", "model", "variant", "n", "win"]]
    print(f"\n{mk} @1.5R (BE 40.0%)"); print(x.to_string(index=False))
