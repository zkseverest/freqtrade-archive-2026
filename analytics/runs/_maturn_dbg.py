import sys, json
sys.argv=["x"]
sys.path.insert(0,"/w/analytics/runs")
import _m2h_zec_maturn as M
import pandas as pd
trades,_=M.load_carrier_trades("zbl_k4",2025)
for t in trades:
    d=-1.0 if t["is_short"] else 1.0
    ords=[(pd.Timestamp(o["order_filled_timestamp"],unit="ms",tz="UTC"),bool(o["ft_is_entry"]),float(o["amount"]),float(o["safe_price"]),o.get("ft_order_tag")) for o in t["orders"]]
    tc=pd.Timestamp(t["close_date"]).tz_convert("UTC")
    nf=[o[:4] for o in ords if not ((not o[1]) and o[0]>=tc)]
    rec=M.pnl_orders(nf,d,tc,float(t["close_rate"]),t["fee_open"],t["fee_close"])+float(t.get("funding_fees") or 0)
    err=rec-t["profit_abs"]
    if abs(err)>5:
        print(round(err,3), t["profit_abs"], t["exit_reason"], t["open_date"], t["close_date"], t["close_rate"], t["leverage"], t.get("funding_fees"))
        for o in t["orders"]:
            print("   ", {k:o.get(k) for k in ("amount","safe_price","ft_order_side","ft_is_entry","ft_order_tag","cost","order_filled_timestamp")})
        print({k:t[k] for k in t if k not in ("orders",)})
        break
