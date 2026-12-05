"""Посделочное сравнение результатов бэктестов старого и нового образа (run_old vs run_new)."""
import glob, json, os, sys, zipfile
ROOT = sys.argv[1] if len(sys.argv) > 1 else "/root/freqtrade-ai/upgrade_2026.8"

def load(run: str, bot: str):
    """Загрузить последний zip результата бэктеста для бота из каталога прогона."""
    zs = sorted(glob.glob(f"{ROOT}/{run}/{bot}/backtest_results/backtest-result-*.zip"))
    if not zs:
        return None, f"нет zip в {run}/{bot}"
    z = zipfile.ZipFile(zs[-1])
    names = [n for n in z.namelist() if n.endswith(".json") and not any(
        s in n for s in ("_config", "signals", "rejected", "exited", "_market_change"))]
    d = json.loads(z.read(names[0]))
    strat = list(d["strategy"].keys())[0]
    return d["strategy"][strat], os.path.basename(zs[-1])

def key(t: dict) -> tuple:
    """Ключ сделки для точного сравнения."""
    return (t["pair"], t["open_date"], t["close_date"], round(t["profit_abs"], 4), t.get("exit_reason"))

for bot in ["bot33", "bot28", "bot22"]:
    o, fo = load("run_old", bot); n, fn = load("run_new", bot)
    if o is None or n is None:
        print(f"{bot}: НЕТ ДАННЫХ old={fo} new={fn}"); continue
    so, sn = set(map(key, o["trades"])), set(map(key, n["trades"]))
    print(f"{bot}: old N={len(o['trades'])} pnl={o['profit_total_abs']:.2f} PF={o.get('profit_factor')} "
          f"| new N={len(n['trades'])} pnl={n['profit_total_abs']:.2f} PF={n.get('profit_factor')} "
          f"| совпало={len(so & sn)} только_old={len(so - sn)} только_new={len(sn - so)}")
    for t in sorted(so - sn)[:5]: print("   только_old:", t)
    for t in sorted(sn - so)[:5]: print("   только_new:", t)
    for k in ["profit_factor", "max_drawdown_account", "winrate", "trade_count_long", "trade_count_short",
              "starting_balance", "final_balance", "backtest_start", "backtest_end"]:
        if o.get(k) != n.get(k): print(f"   {k}: old={o.get(k)} new={n.get(k)}")
