"""
Генератор Итерации 1 фабрики XLM (H1 + плацебо-контроль отбора, бриф §4.H1 / §5.A1):
лайт q80×trailc1 (референс mp5_xlm520_v_q80_tc1, сид 42, IS-3г) с sl-головой на
пер-парном win6-ядре XLM (`analytics/runs/xlm_fc/win6_it1/core.json`) вместо структурного
weights-14; плюс 30 случайных наборов того же размера (Ч2 P-11a); плюс вариант
«weights-14 + win6-ядро» (наращивание — контроль, не приоритет: урок v19 «чистка > наращивание»).

Механизм передачи набора (проверен в Итерации 0): без `macross_feature_set`, блоки
[geometry, ext, context], список в `macross_head_cols["&-sl"]`.
Выход: user-data-ai/configs/pairs/xlm_fc/xfc1_*.json + run_queue_xfc1.tsv
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path("/home/dev/trade")
CFG_DIR = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc"
REF = CFG_DIR / "_ref_mp5_xlm520_v_q80_tc1.json"
WIN6 = ROOT / "analytics" / "runs" / "xlm_fc" / "win6_it1"
MODEL = "XGBoostMultiMACross"


def mk(base: dict, name: str, sl_cols: list[str]) -> None:
    """Конфиг лайт-конструкции с заданной sl-головой; свой identifier и bot_name."""
    cfg = copy.deepcopy(base)
    cfg["bot_name"] = f"MACross-XFC1-{name}"
    cfg["freqai"]["identifier"] = name
    cfg["freqai"].pop("macross_feature_set", None)
    cfg["freqai"]["macross_feature_blocks"] = ["geometry", "ext", "context"]
    cfg["freqai"]["macross_heads"] = ["sl"]
    cfg["freqai"]["macross_head_cols"] = {"&-sl": sl_cols}
    (CFG_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))


def main() -> None:
    base = json.loads(REF.read_text())
    weights14: list[str] = base["freqai"]["macross_head_cols"]["&-sl"]
    core = json.loads((WIN6 / "core.json").read_text())
    w6 = core["engine_cols"]
    rand = json.loads((WIN6 / "random_sets.json").read_text())
    q: list[str] = []

    mk(base, "xfc1_w6_v_q80_tc1_s42", w6)
    q.append(f"h1\txfc1_w6_v_q80_tc1_s42\t-\t{MODEL}")
    merged = weights14 + [c for c in w6 if c not in weights14]
    mk(base, "xfc1_w14w6_v_q80_tc1_s42", merged)
    q.append(f"h1\txfc1_w14w6_v_q80_tc1_s42\t-\t{MODEL}")
    for key, cols in rand.items():
        name = f"xfc1_{key}_v_q80_tc1_s42"
        mk(base, name, [f"%-{c}" for c in cols])
        q.append(f"placebo\t{name}\t-\t{MODEL}")

    (CFG_DIR / "run_queue_xfc1.tsv").write_text("\n".join(q) + "\n")
    print(f"конфигов: {len(q)} (w6={len(w6)}, w14+w6={len(merged)}, случайных {len(rand)})")


if __name__ == "__main__":
    main()
