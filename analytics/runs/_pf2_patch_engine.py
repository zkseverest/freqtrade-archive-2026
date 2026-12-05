#!/usr/bin/env python3
"""Копия ML-движка pf2 (16.10.2026, решение пользователя: портфельные боты по всем эшелонам) — из `strategies_macross2h_pf_lev` (пер-парные конструкции +
плечо из `macross.leverage`). Новое: секции `maturn`, `exit_ml`, `exit_regime`, `exit_cross`, `regime_dcbb` — тоже пер-парные: свойство класса возвращает
секцию, разобранную из эффективного конфига текущей пары (`_eff_config()`); без `macross_pairs` или вне контекста пары — глобальное значение из `bot_start`
(поведение бит-в-бит прежнее). ЗАПУСК (VPS-2): python3 _pf2_patch_engine.py /root/freqtrade-ai/strategies_macross2h_pf2/MACrossFreqAI_2h.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
anchor = "    return property(get, set_)\n"
i = s.index("def _pp_property(name: str) -> property:")
j = s.index(anchor, i) + len(anchor)
add = '''

def _ppx_property(name: str) -> property:
    """Пер-парная СЕКЦИЯ слоя (копия pf2, 16.10.2026): `maturn` / `mlx` / `xreg` / `xcr` / `rgf` текущей пары из её эффективного конфига
    (`macross_pairs[пара]`, ключ общей секции выигрывает); без `macross_pairs` или вне контекста пары — глобальное значение из `bot_start` (бит-в-бит)."""
    def get(self):
        g = self.__dict__.get("_gx_" + name)
        pair = self._cur_pair()
        if not pair or not self._pp_section(pair):
            return g
        cache = self.__dict__.setdefault("_ppx_cache", {})
        key = (name, pair)
        if key not in cache:
            cache[key] = _PPX_PARSERS[name](self._eff_config())
        return cache[key]

    def set_(self, value):
        self.__dict__["_gx_" + name] = value
    return property(get, set_)


_PPX_PARSERS: dict = {"maturn": exit_maturn.cfg_maturn, "mlx": exit_ml.cfg_exit_ml, "xreg": exit_regime.cfg_exit_regime,
                      "xcr": exit_cross.cfg_exit_cross, "rgf": regime_dcbb.cfg_regime_dcbb}
'''
s = s[:j] + add + s[j:]
n1 = len(re.findall(r"^    maturn: dict = \{\}\n", s, flags=re.M))
n2 = len(re.findall(r"^    mlx: dict = \{\}\n", s, flags=re.M))
assert n1 == 1 and n2 == 1, (n1, n2)
s = re.sub(r"^    maturn: dict = \{\}\n", "    maturn = _ppx_property(\"maturn\")   # копия pf2: пер-парная секция\n", s, flags=re.M)
s = re.sub(r"^    mlx: dict = \{\}\n", "    mlx = _ppx_property(\"mlx\")\n    xreg = _ppx_property(\"xreg\")\n    xcr = _ppx_property(\"xcr\")\n    rgf = _ppx_property(\"rgf\")\n", s, flags=re.M)
p.write_text(s)
print("патч pf2 применён:", p)
