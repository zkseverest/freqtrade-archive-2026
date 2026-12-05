import pandas as pd, numpy as np
d="/freqtrade/analytics/runs/season/"
X=pd.read_csv(d+"lead_predictors.csv"); P=pd.read_csv(d+"bt_trades_panel_base.csv")
G=P.groupby(["pair","year","q"]).agg(pnl=("pnl","sum")).reset_index()
J=X.merge(G,on=["pair","year","q"])
J["two"]=(J.nflags==2).astype(int)
# 1) где по времени сидят «оба флага»
t=J.groupby(["year","q"]).agg(пар=("pair","size"),оба_флага=("two","sum"),pnl_все=("pnl","mean")).round(1)
on=J[J.two==1].groupby(["year","q"]).pnl.mean().round(1); off=J[J.two==0].groupby(["year","q"]).pnl.mean().round(1)
t["pnl_оба"]=on; t["pnl_остальные"]=off; t["Δ"]=(on-off).round(1)
print(t.to_string())
m=t.dropna(subset=["Δ"])
print("\nкварталов, где есть и те и другие:",len(m),"; Δ>0 в",int((m["Δ"]>0).sum()),"; медиана Δ",m["Δ"].median())
# 2) разложение: эффект квартала vs внутри квартала
J["pnl_dm"]=J.pnl-J.groupby(["year","q"]).pnl.transform("mean")
print("\nпосле вычитания среднего квартала: оба флага %.1f (N %d) против остальных %.1f"%(J[J.two==1].pnl_dm.mean(),J.two.sum(),J[J.two==0].pnl_dm.mean()))
J["hi"]=J.groupby(["year","q"]).rv30.rank(pct=True)
for lo,hi,n in ((0,1/3,"нижняя треть rv30 в квартале"),(1/3,2/3,"средняя"),(2/3,1.01,"верхняя")):
    s=J[(J.hi>lo)&(J.hi<=hi)]
    print(f"{n:32} N {len(s):3d}  PnL {s.pnl.mean():6.1f}  за вычетом квартала {s.pnl_dm.mean():+6.1f}  в плюсе {100*(s.pnl>0).mean():.1f} %")
# 3) по годам: верхняя против нижней трети rv30 внутри квартала
J["terc"]=np.where(J.hi<=1/3,"низ",np.where(J.hi>2/3,"верх","сер"))
y=J.pivot_table(index="year",columns="terc",values="pnl",aggfunc="mean").round(1); y["верх−низ"]=(y["верх"]-y["низ"]).round(1)
print("\nпо годам, средний PnL квартала по третям rv30 (между парами):"); print(y.to_string())
