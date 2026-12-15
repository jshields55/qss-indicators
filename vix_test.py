import numpy as np, pandas as pd
from qss_backtest import *
DATA = {"US30":"data_us30.csv","SPX500":"data_spx.csv","NAS100":"data_nas.csv","DAX":"data_dax.csv","XAUUSD":"data_xau.csv","XAGUSD":"data_xag.csv"}
def in_window(idx, a, b):
    ny = idx.tz_convert("America/New_York"); hm = ny.hour*100 + ny.minute
    return (hm >= a) & (hm < b)
rows = []
for mk, path in DATA.items():
    df = load(path); vx = vix_flags(df, "data_vix.csv")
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
R = pd.DataFrame(rows); R.to_csv("vix_results.csv", index=False)
g = R.groupby(["model","sel","vix","k"]).agg(n=("n","sum"), wins=("wins","sum"), longs=("longs","sum"), shorts=("shorts","sum")).reset_index()
g["win%"] = (100*g.wins/g.n).round(1); g["BE%"] = (100/(1+g.k)).round(1); g["edge"] = (g["win%"]-g["BE%"]).round(1)
g["se"] = (100*np.sqrt(g["BE%"]/100*(1-g["BE%"]/100)/g.n)).round(1)
g["avgR"] = (g["win%"]/100*g.k - (1-g["win%"]/100)).round(3)
print("POOLED across US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD")
print(g.sort_values(["model","sel","k","vix"]).drop(columns="wins").to_string(index=False))
x = R[(R.k==1.5)&(R.sel=="all signals")].assign(win=lambda d:(100*d.wins/d.n).round(1))
print("\nPer market, all signals, TP 1.5R (BE 40.0%)")
print(x.pivot_table(index=["market","model"], columns="vix", values=["win","n"]).to_string())
