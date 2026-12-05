#!/usr/bin/env python3
"""
Grid-Range m3 (бриф §10.1(а)): проверка вьюера FreqUI ВПС2 по API — для каждого единого результата из карты слияний `/api/v1/backtest/history/result`
отдаёт 36 пар в results_per_pair, сделок = N слияния; плюс наличие в `/api/v1/backtest/history`. Только чтение.
    python3 check_m3_api.py backtest_results/grid_m3/merge_map.json [префикс тега]
"""
from __future__ import annotations

import base64
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:8090"


def token() -> str:
    req = urllib.request.Request(f"{BASE}/api/v1/token/login", method="POST")
    req.add_header("Authorization", "Basic " + base64.b64encode(b"ft:ft").decode())
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["access_token"]


def get(path: str, tok: str):
    req = urllib.request.Request(f"{BASE}{path}")
    req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def main() -> None:
    mp = json.load(open(sys.argv[1]))
    pfx = sys.argv[2] if len(sys.argv) > 2 else "m3_"
    tok = token()
    hist = {(h.get("filename"), h.get("strategy")) for h in get("/api/v1/backtest/history", tok)}
    ok_all = True
    for r in mp:
        if not r.get("ok") or not r["tag"].startswith(pfx):
            continue
        res = get(f"/api/v1/backtest/history/result?filename={r['filename']}&strategy={r['strategy']}", tok)
        s = res["backtest_result"]["strategy"][r["strategy"]]
        pairs = [x["key"] for x in s["results_per_pair"] if x["key"] != "TOTAL"]
        n = len(s["trades"])
        ok = len(pairs) == r["pairs"] and n == r["N_merged"] and (r["filename"], r["strategy"]) in hist
        ok_all &= ok
        print(f"{r['tag']}: {r['filename']} · в истории {'да' if (r['filename'], r['strategy']) in hist else 'нет'} · пар {len(pairs)} · сделок {n} "
              f"(слияние {r['N_merged']}) · Σ {s['profit_total_abs']:+.2f} · {'OK' if ok else 'FAIL'}")
    print("API_OK" if ok_all else "API_FAIL")


if __name__ == "__main__":
    main()
