import json
for n in (34, 35):
    p = f"bot{n}/cfg_bt.json"; c = json.load(open(p)); c["timerange"] = "1789473600-20261005"
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1); print(n, c["timerange"])
