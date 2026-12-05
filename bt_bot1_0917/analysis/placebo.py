"""ML-гейт против случайного отсева той же доли: берём сделки прогона без гейтов и 20 000 раз
случайно выбираем столько же сделок, сколько оставил гейт."""
import glob, json, zipfile
import numpy as np, pandas as pd
W="/w"; RNG=np.random.default_rng(42); N=20000
PER={"p1":("2026-06-23","2026-08-24"),"p2":("2026-08-24","2026-09-14")}
def load(tag):
    z=sorted(glob.glob(f"{W}/results/{tag}/backtest-result-*.zip"))[-1]
    with zipfile.ZipFile(z) as zf:
        n=[x for x in zf.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x][0]
        t=pd.DataFrame(json.loads(zf.read(n))["strategy"]["PPRFreqAI_TC_F0nf"]["trades"])
    t["open_date"]=pd.to_datetime(t["open_date"],utc=True)
    return t.rename(columns={"profit_abs":"pnl"})
for per,(a,b) in PER.items():
    a,b=pd.Timestamp(a,tz="UTC"),pd.Timestamp(b,tz="UTC")
    ng=load(f"nogate_{per}"); ml=load(f"full_{per}")
    ng=ng[(ng.open_date>=a)&(ng.open_date<b)]; ml=ml[(ml.open_date>=a)&(ml.open_date<b)]
    p=ng.pnl.to_numpy(float); k=len(ml)
    sims=np.array([RNG.choice(p,k,replace=False).sum() for _ in range(N)])
    obs=ml.pnl.sum()
    print(f"\n=== {per} ===")
    print(f"без гейтов: {len(p)} сделок, {p.sum():.1f} USDT ({p.mean():.2f} на сделку)")
    print(f"с гейтами:  {k} сделок, {obs:.1f} USDT ({ml.pnl.mean():.2f} на сделку)")
    print(f"случайный отбор {k} из {len(p)}: медиана {np.median(sims):.1f}, "
          f"5–95 % {np.percentile(sims,5):.1f} … {np.percentile(sims,95):.1f}")
    print(f"доля случайных отборов не хуже гейта: {(sims>=obs).mean():.3f}  "
          f"(гейт лучше медианы на {obs-np.median(sims):.1f} USDT, {(obs-np.median(sims))/sims.std():.2f} σ)")
