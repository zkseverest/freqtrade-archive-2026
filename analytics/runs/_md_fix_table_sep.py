#!/usr/bin/env python3
"""
Исправление markdown-таблиц, у которых строка-разделитель `|---|…|` по числу колонок не равна заголовку (09.10.2026: `_m2h_t2_table.py` печатал разделитель
на одну колонку длиннее — в GitHub-markdown такая таблица не распознаётся). Меняются только строки-разделители сразу после строки-заголовка; числа не трогаются.
ЗАПУСК: python3 analytics/runs/_md_fix_table_sep.py <file.md> [...]  (правка на месте; печатает число исправленных таблиц)
"""
from __future__ import annotations

import re
import sys

SEP = re.compile(r"(\|-+)+\|")


def fix(path: str) -> int:
    lines = open(path, encoding="utf-8").read().split("\n")
    n = 0
    for i in range(1, len(lines)):
        prev, cur = lines[i - 1], lines[i]
        if SEP.fullmatch(cur) and prev.startswith("|") and cur.count("|") != prev.count("|"):
            lines[i] = "|---" * (prev.count("|") - 1) + "|"
            n += 1
    if n:
        open(path, "w", encoding="utf-8").write("\n".join(lines))
    return n


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f, fix(f))
