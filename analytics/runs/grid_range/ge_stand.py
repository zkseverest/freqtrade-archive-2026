"""
Grid-Range — офлайн-стенд ступеней F (факты) и R (деньги) расширенной программы (бриф `agent/factory/briefs/Grid_Range_2026-10.md`).

Индикаторы, состояния, триггеры, средняя — ТОЛЬКО из `analytics.signals.grid_range` (тот же код, что у движка `GridRangeBaseline`).
Исполнение — порт семантики движка по 1h-барам: сигнал на закрытом баре ТФ i → вход по open бара i+1; на каждой 1h-свече по порядку
freqtrade: (1) решётка на open (тейк верхней докупки LIFO, затем докупка — не более одной на бар ТФ, не в баре ТФ последнего ордера),
(2) основной выход по ЗАКРЫТОМУ бару ТФ (средняя / CUSUM против / слом края / режим / тайм-стоп / барьер) по open 1h-свечи,
(3) стоп внутри 1h-бара (гэп → по open). Стоп заморожен (край коридора сигнального бара ∓ отступ или первый вход ∓ sl·ATR).
Издержки: комиссия 0.06 % × 2 на ногу, проскальзывание GRID_SLIP (0.02 % × 2; 0 для сверки с freqtrade), фандинг по расчётным моментам (8h).
Стейк 100 USDT × плечо 3 на ногу; одна сделка на пару; сигнал на баре выхода не берётся; лонг и шорт на одном баре взаимно гасятся.

Запуск (в контейнере freqtrade, PYTHONPATH=/home/dev/trade; см. `run_stand.sh`):
    python analytics/runs/grid_range/grid_stand.py --tag v1 --years 2022-2025 [--pairs BTC ZEC] [--workers 1]
        --base '{"vol_min":0.5}' --grid '{"trigger":["dev","edge"],"cs_exit":[0,1]}'       # узлы = база × декартово произведение сетки
        [--nodes nodes.json]                                                               # либо явный список узлов
    python analytics/runs/grid_range/grid_stand.py --facts --tag F1 --years 2022-2025 [--pairs ...]   # ступень F (события без цепочки)
Выход: out/<tag>/nodes.csv, trades.feather (все сделки всех узлов), summary.csv (узел × год × сторона), pairs.csv (узел × пара × год);
       --facts: out/<tag>/facts.csv (вариант × год: N, P(средняя), P(слом), P(барьер), медиана баров).

Ось ml (ступень M, 13.10.2026, бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §3): гейт по дампу предсказаний (`--pred-dir`, через
запятую — несколько дампов, головы объединяются; файл <пара>.feather: date, do_predict, &-<голова>, ref_*). Спецификация — `grid_gate`:
none (бит-в-бит) · base_dp (сигналы на популяции do_predict == 1) · veto:<голова>:<q> · seek:<голова>:<q> · abs:<голова>:<h> · and_up… ·
атомы через «+» (И); опции порога после «@»: pf<N> — по ПОРТФЕЛЮ, последние N событий всех 36 пар строго раньше бара (по умолчанию pf100),
w<N> — по паре (окно N событий), m<N> — минимум событий (10). События порога = сигналы узла без ML по всей истории кадра (без окна лет)
с do_predict == 1 (файл out/_pf/<ключ>.feather, `ensure_pf_events`). Сделка сигнала не зависит от цепочки → кэш симуляций по паре
(`sim_cache`): узлы, отличающиеся только ml, и розыгрыши плацебо не пересчитывают сделки. --placebo-kind ml — случайное вето той же доли
допущенных событий (по паре и году, блоки — сутки) на популяции do_predict == 1 (контроль (а) брифа), сводка out/<tag>/placebo_ml.csv.

Копия `gs_stand.py` (фабрика Grid_1h4h_P4, бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §1–§2, 26.10.2026) = `grid_stand_tf.py` части 3 + ключи части 4
(умолчания = выкл.; регрессия «ключи выкл. = часть 3 побайтно» — журнал s·0). Ядро `grid_range` (на ВПС2 = `grid_range_tf.py`) не правится: всё новое — здесь.
  Стороны:   vol_min_short — ранг ATR % шорта отдельно (лонг — vol_min); confirm_win_short — окно подтверждения шорта (−1 = как confirm_win); sl_short — стоп шорта
             в ATR (0 = sl); base_tp_atr / base_tp_atr_short — цель «средняя ± k·ATR сигнального бара» (−99 = как лонг); htf200 off | with | against — лонг над / шорт под
             дневной EMA200 закрытых дней (against — зеркально); htf_dist_l / htf_dist_s — растянутость от дневной EMA20 по сторонам (k > 0 — только растянутые на ≥ k дневных
             ATR, k < 0 — только нерастянутые).
  Паттерны:  pat (off | pin | ppr | ob | any | eng | tb | ib | fb | h2pin | h4pin | h4ppr | h4ob | h4eng | h4any, «|» — ИЛИ) — подтверждение стенда (kernel confirm = off):
             паттерн на текущем баре, сетап — на нём же (pat_win 0) или на одном из последних pat_win баров (шорт — pat_win_short, −1 = как лонг); fb — ложный пробой
             границы области (тень за VAL / VAH на ≥ fb_x·ATR, закрытие внутри); eng — поглощение телом; tb — двухсвечной разворот (тела ≥ 0.6 диапазона, второе
             закрытие ≥ open первого − 0.2 тела); ib — внутренний бар и закрытие за его краем в сторону возврата; h<k><pat> — паттерн бара 2h / 4h, собранного из 1h
             по закрытым барам (только 1h); confirm_rnd_p > 0 — плацебо: колонки паттерна (pat и kernel confirm) — случайные флаги той же доли по году пары (сид).
  «ИЛИ»:     combo («core+edge+fb», токены: core — триггер узла; имена триггеров ядра; fb; lvlreb; extc) — объединение сетапов, одна позиция на пару; колонка setup
             (биты токенов в порядке записи) при GRID_P4_COLS; combo_rnd > 0 — плацебо: сетапы кроме первого заменены случайными барами той же частоты.
  Фильтры:   mfilt «[L.|S.]метрика:мин:макс+…» (пусто — без границы) по метрикам сигнального бара (va_w, vol_rel, vol_rel30, vol_conc, vol_ent, vol_slope, vol_tz,
             poc_drift (|…|), vol_edge, g_w, vol_rank, atrp_bar, ema200d, htf_dist); mfilt_rnd > 0 — плацебо «случайный фильтр той же доли» (число сигналов по году пары).
  ATR % портфеля: pf_atr_q > 0 — вход, если ATR % сигнального бара выше квантили q ATR % последних pf_atr_w сигналов портфеля (36 пар, строго раньше, ≥ 10 событий;
             события — сигналы узла без правила по всей истории, файл out/_pfa/<ключ>.feather), pf_atr_side both | long | short; pfa_rnd > 0 — плацебо той же доли.
  Общий контроль фильтров sub_rnd > 0 (--placebo-kind sub): столько же сигналов по году пары и стороне, выбранных случайно из сигналов узла без фильтров сторон / области
             (vol_min_short, htf200, htf_dist_l / _s, fund, mfilt, xfilt, pf_atr_q). Условие докупки add_mf — по метрике последнего закрытого бара ТФ.
  S2 (правила блока T): xfilt «[L.|S.]признак:мин:макс+…» — признаки кэша Feature Lab части 1 на сигнальном баре (GRID_XCACHE — каталог cache_<ТФ>; стенд монтирует
             runs/grid_1h4h только на чтение).
  Метрики области (окно профиля vp_n, только прошлые бары): va_w = (VAH − VAL) / ATR; vol_rel(30) — средний объём окна / средний за 365 (30) дней; vol_conc — доля
             объёма в корзинах POC ± 1 к равномерной; vol_ent — нормированная энтропия профиля; vol_slope — объём последней трети окна / первой; vol_tz — (среднее
             последней трети − первой) / σ окна; poc_drift — (POC − POC n баров назад) / ATR; vol_edge — доля объёма области в крайних четвертях её ширины.
  GRID_P4_COLS=1 — колонки этих метрик, флагов паттернов, режима, фандинга, MFE / MAE сделки в ATR и исхода «закрытие вне области за 24 / 48 ч» в trades.feather.
  --placebo-kind pat | combo | mfilt | pfa — розыгрыши с сидами 1000 + d соответствующего ключа (кэш сделок общий), placebo.feather с колонкой side.

Копия `gc_stand.py` (фабрика Grid_1h4h_P5, бриф `agent/factory/briefs/Grid_1h4h_P5_2026-10.md` §2.2–§2.3, 26.10.2026) = `gs_stand.py` части 4 + ключи части 5
(умолчания = выкл.; регрессия «ключи выкл. = часть 4 побайтно» — журнал c·0):
  GK:        gk_short_min > 0 — шорт только при волатильности Гармана — Класса сигнального бара gk_vol(gk_n) ≥ порога (NaN — входа нет; формула —
             `analytics.signals.grid_gk`, та же у движка GridRangeP5 и Feature Lab); фильтр — после гашения сторон, как mfilt; входит в sub_rnd.
  Блок H (оси шорта 4h): short_setup core | fb | or (+ плацебо short_setup_rnd), pat_short (паттерн только для шорта), htf200_s below | above, wk_s ±1 (неделя),
             btc24_s (ход BTC за 24 ч в ATR: k < 0 — ≤ k, k > 0 — ≥ k), fund_s_min (фандинг ≥ порога) — фильтры шорта после гашения сторон, входят в sub_rnd.
  GRID_P4_COLS=1 — дополнительно колонки gk30 / gk8 (gk_vol 30 / 8 баров ТФ на сигнальном баре), btc24, wk_dir.

Копия `ge_stand.py` (фабрика Grid_1h4h_P7, бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.3, 27.10.2026) = `gc_stand.py` части 5 + гейт ML по сторонам
(атомов ниже нет — код части 5 без изменений; регрессия «гейт выкл. = часть 5 побайтно» и «veto = veto части 5» — журнал e·3):
  атомы оси ml  vetoL:<голова>:<q> / vetoS:<голова>:<q> — вето только сигналов своей стороны; порог — квантиль q баллов последних pf событий портфеля ЭТОЙ стороны
             (файл событий порога — тот же out/_pf/<ключ>.feather, отбор по колонке side); veto:<голова>:<q> — как часть 5 (общий порог по событиям обеих сторон, обе стороны);
             сочетания через «+» (И); раздельные пороги = vetoL:г:q1+vetoS:г:q2; вето одной стороны = только vetoL / vetoS. Балл — прогноз головы как есть (одна модель на обе
             стороны с признаком стороны, «выше = лучше»). Плацебо ML — доля допущенных событий по году пары ОТДЕЛЬНО по сторонам, розыгрыш по дням на каждой стороне.
  цикл 2 (бриф §2.6 п. 3, 28.10): правило без ML gpos_s / gpos_l — шорт только из верхней части канала узла (g_pos ≥ gpos_s), лонг — из нижней (g_pos ≤ 1 − gpos_l);
             плацебо --placebo-kind gpos (gpos_rnd) — та же доля по году пары и стороне из сигналов узла до правила; GRID_P4_COLS=1 — колонка g_pos сигнального бара.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time
import warnings
import zlib
from multiprocessing import Pool
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=RuntimeWarning)

sys.path.insert(0, "/home/dev/trade")
from analytics.signals import grid_range as gc  # noqa: E402
from analytics.signals import grid_levels_tf as glt  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402

DATA_DIR = "/home/dev/trade/user-data-ai/data/binance/futures"
OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
FEE = 0.0006
SLIP = float(os.environ.get("GRID_SLIP", "0.0002"))
M5_COLS = os.environ.get("GRID_M5_COLS", "") == "1"          # m5: колонки re / legs_h в trades.feather (окружение наследуется воркерами forkserver)
STAKE = 100.0
LEV = 3.0
NOTIONAL = STAKE * LEV
PAIRS_ALL = ("1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP "
             "POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC").split()
FIRST_YEAR: Dict[str, int] = {"ARPA": 2023, "OP": 2023, "SUI": 2024, "TAO": 2025, "POL": 2025}
MAX_GAP_SHARE = 0.01

# Параметры исполнения (те же ключи и умолчания, что у движка `GridRangeBaseline.EXEC_DEFAULTS`)
EXEC_DEFAULTS: Dict = {
    "step": 1.0, "add_mode": "step", "max_adds": 3, "add_mult": 1.0, "max_entries": 12,
    "level_mode": "step",      # step | edge | swing | touch | vp — уровни докупок (edge = одна у края; синоним add_mode edge)
    "add_cond": "always",      # always | vdecay (ATR3/ATR14 последнего закрытого бара ≤ quiet_add) | cs_ok (не было CUSUM против с входа) |
                               # pin / ppr / ob / candle — докупка только по закрытому бару ТФ с разворотным паттерном, чей low коснулся уровня
                               # (лонг; шорт зеркально); исполнение по open первой 1h-свечи после закрытия (подтверждение разворота на уровне решётки)
    "add_vol": 0.0,            # для паттерн-докупки: объём бара ≥ k × SMA20 объёма (0 = off)
    "quiet_add": 0.8,
    "base_exit": "mean", "base_tp": 0.0, "mid_frozen": 0, "xf": 0,   # xf > 0 — цель сравнивается с EMA(xf) закрытий (R8 MR-Range)
    "aux_exit": "prev", "aux_tp": 1.0,
    "sl_mode": "edge", "sl_off": 0.5, "sl": 2.0,   # sl_mode: edge — за краем коридора ∓ sl_off·ATR; atr — первый вход ∓ sl·ATR14; pct — первый вход ∓ sl % цены
    "sl_cap": 0.0,             # потолок стопа atr/pct в % цены первого входа: стоп не дальше cap % (0 = off; указание пользователя 13.10 — ликвидация при плече)
    # цель «дальняя граница области стоимости» и тейки по ногам (указание пользователя 13.10), умолчания = выкл. (бит-в-бит):
    "tgt": "mean",             # mean — цель всей позиции по средней (base_exit); far — дальняя граница области стоимости (VAH лонг / VAL шорт); poc — POC;
                               # mix — средняя + tgt_k·(граница − средняя)
    "tgt_exec": "close",       # close — закрытие бара ТФ за целью → выход по open следующей 1h (как mean); touch — касание 1h-свечой (лимит на уровне последнего
                               # закрытого бара ТФ), цена = уровень или open, если он лучше; проверяется после стопа той же свечи
    "tgt_frozen": 0,           # 1 — уровень цели заморожен на сигнальном баре; 0 — уровень последнего закрытого бара ТФ
    "tgt_k": 0.5,
    "split": "off",            # частичный тейк по средней при tgt ≠ mean: legs — закрыть докупки, первая нога держится до цели (одна нога — держится);
                               # legs_adds — то же, но без докупок выход по средней как у базы; frac — закрыть долю split_frac каждой ноги; остаток — до цели / стопа / барьера
    "split_frac": 0.5,
    "split_re": 0,             # 1 — остаток после частичного тейка закрывается по open, если закрытие ТФ вернулось за среднюю против позиции (причина re)
    "hb": 96, "ts": 0, "exit_adx": 0.0,
    "cs_exit": 0, "break_exit": 0,
    "regime_exit": "off",      # выход всей позиции при старте тренда против позиции на закрытом баре: токены через «+» из gc.ONSETS или any
    "fund": 0, "sides": "both", "size": "off",
    # фабрика f1 блок А (12.10): общие правила по признакам рынка, умолчания = выкл. (бит-в-бит)
    "adds_lo_atr": 0.0,        # ATR14 / цена сигнального бара < порога (%) → докупок не больше adds_lo_max (0 = off)
    "adds_lo_max": 2,
    "btc_corr_max": 0.0,       # вход только при корреляции дневных доходностей пары с BTC за btc_corr_days закрытых дней ≤ порога (0 = off)
    "btc_corr_days": 90,
    # фабрика f1 блок Б (12.10), умолчания = выкл. (бит-в-бит):
    #   level_mode "band" — уровни докупок от ленты Боллинджера сигнального бара: средняя ленты ∓ (bb_k + k·step)·σ (step в σ), только дальше цены входа;
    #   last_cond — последняя нога решётки только по паттерну (pin / ppr / ob / candle — семантика add_cond), остальные — как add_cond;
    #   full_ts — все уровни исполнены и после последней докупки прошло ≥ full_ts закрытых баров ТФ → выход всей позиции по open (0 = off);
    #   size "natri" — стейк всех ног × clip(natr / natr_ref, 0.5, 2) по сигнальному бару (natr = ATR14 / close, natr_ref — медиана natr за 365 д, min 90 д), как движок
    "last_cond": "off",
    "full_ts": 0,
    # ступень M (13.10): гейт ML по дампу предсказаний (`grid_gate`, --pred-dir); none — бит-в-бит
    "ml": "none",
    # программа m5 (бриф §13, 15.10), умолчания = выкл. (бит-в-бит):
    #   sl_mode "off" — стопа движка нет: остаётся начальный стоп freqtrade −0.99 маржи (цена p0 ∓ 0.99 / плечо от первого входа) → выход ликвидацией / по средней / барьером;
    #   sl_mode "va" — S-stop: стоп у сглаженной границы области сигнального бара (заморожен): лонг VAL_s − sl·ATR, шорт VAH_s + sl·ATR;
    #   liq 1 — модель ликвидации freqtrade: цена ликвидации от средней цены ног (D(L) с буфером 0.05 и mmr пары, GRID_MMR), проверка после стопа на каждой 1h-свече,
    #           исполнение по цене ликвидации (или open, если он хуже) — причина liq;
    #   lev — плечо узла (0 — общее LEV = 3): нотионал ноги = стейк × плечо, D(L) ликвидации;
    #   va_smooth off | ema6 | med12 | hyst<x> — сглаживание границ области (только для правил ПОСЛЕ входа: S-stop, S-exit, перезаход); va_vp_n — окно области этих правил (0 — vp_n узла);
    #   va_exit ≥ 0 — S-exit: закрытие ТФ за текущей сглаженной границей на ≥ va_exit·ATR14 → выход всей позиции (причина vax); −1 — выкл.;
    #   reentry W > 0 — перезаход после выхода по stop / liq / vax: первое закрытие ТФ внутри сглаженной области (лонг close ≥ VAL_s, шорт close ≤ VAH_s) в окне W ч
    #           после выхода (бар > бара выхода) → новая сделка той же стороны от этого бара (новый стоп и решётка от новой цены), без сигнала, пин-бара и ML-гейта;
    #           reentry_max — перезаходов на исходную сделку.
    "liq": 0, "lev": 0, "va_smooth": "off", "va_vp_n": 0, "va_exit": -1.0, "reentry": 0, "reentry_max": 1,
    # фабрика Grid_1h4h_P2, блок L (бриф §2.2, 22.10; порт m10L линии 2H через `grid_levels_tf`), умолчания = выкл. (бит-в-бит):
    #   sl_mode "level" — стоп первого входа ∓ sl·ATR (опора), для сделок «прокол» / «у уровня» по sl_lvl (e20 | e50 | both) — L ∓ sl_x·ATR, только ужесточение;
    #           sl_pierce > 0 — только проколы мельче sl_pierce ATR (d ≥ −sl_pierce); lvl_near — граница «у уровня» (0.25 ATR m10L);
    #   size "level" — множитель стейка всех ног size_mult «прокол,у уровня,недоход,далеко» по состоянию уровня size_lvl сигнального бара;
    #   lvl_shift D — плацебо-уровень: окна E20 / E50 сдвинуты на D дней назад.
    "sl_lvl": "e50", "sl_x": 1.0, "sl_pierce": 0.0, "lvl_near": 0.25, "size_lvl": "e50", "size_mult": "", "lvl_shift": 0,
    # фабрика Grid_1h4h_P2, блок E (бриф §2.4), умолчания = выкл. (бит-в-бит):
    #   ent_x — триггер первого входа стенда вместо / вместе с триггером ядра (состояние, окно лет, сторона — как у узла):
    #     lvlreb — отскок от прокола 20 / 50-дневного экстремума ent_lvl (e20 | e50 | both): за последние ent_k баров ТФ low < L, закрытие выше L и ниже средней (лонг; шорт зеркально);
    #     lvlreb_and — триггер ядра И lvlreb; extc — причинный экстремум: бар t − 2 — минимум low окна ent_o баров до него включительно, low[t − 1] и low[t] выше, закрытие ниже средней;
    #     randm:<core | lvlreb | extc> — плацебо: случайные бары с тем же числом сигналов по паре и году, что у базового триггера, среди баров состояния (сид ent_seed);
    #   trail_x > 0 — трейлинг-стоп: после хода ≥ trail_act·ATR от первого входа (экстремум закрытых 1h-баров) стоп подтягивается к экстремуму ∓ trail_x·ATR (причина trail).
    "ent_x": "off", "ent_o": 6, "ent_lvl": "both", "ent_k": 3, "ent_seed": 0, "trail_x": 0.0, "trail_act": 1.0,
    # блок M2, X7 (бриф §2.3 / §2.4): выход по прогнозу «режим сломается» — на закрытии бара ТФ после входа прогноз головы mlx_head (дамп --pred-dir; «выше = лучше»,
    #   P продолжения режима) < mlx_thr → выход всей позиции по open следующего часа (причина mlx); NaN прогноза — выхода нет; "" — выкл.
    "mlx_head": "", "mlx_thr": 0.0,
    # фабрика Grid_1h4h_P4 (бриф §1–§2, 26.10), умолчания = выкл. (бит-в-бит с частью 3) — описание в шапке модуля
    "vol_min_short": 0.0, "confirm_win_short": -1, "sl_short": 0.0, "base_tp_atr": 0.0, "base_tp_atr_short": -99.0,   # −99 — как у лонга (s·5: −1 путал −0.5 с меткой)
    "htf200": "off", "htf_dist_l": 0.0, "htf_dist_s": 0.0,
    "pat": "off", "pat_win": 0, "pat_win_short": -1, "fb_x": 0.25, "confirm_rnd_p": 0,
    "combo": "off", "combo_rnd": 0,
    "mfilt": "", "mfilt_rnd": 0,
    "pf_atr_q": 0.0, "pf_atr_w": 100, "pf_atr_side": "both", "pfa_rnd": 0,
    "add_mf": "",              # докупка только если метрика области последнего закрытого бара ТФ проходит фильтр («[L.|S.]метрика:мин:макс+…», как mfilt); "" — выкл.
    "sub_rnd": 0,              # плацебо фильтров сторон / области: столько же сигналов по году пары и стороне, выбранных случайно из сигналов узла без фильтров
                               # (vol_min_short, htf200, htf_dist_l / _s, fund, mfilt, xfilt, pf_atr_q сброшены); 0 — выкл.
    "xfilt": "",               # блок T → S2: фильтр «[L.|S.]признак:мин:макс+…» по признакам кэша Feature Lab части 1 на сигнальном баре (каталог GRID_XCACHE/<пара>.feather,
                               # дата строки = начало сигнального бара, как в gs_tree.py); NaN — входа нет; "" — выкл.
    # фабрика Grid_1h4h_P5 (бриф §2.2, 26.10), умолчания = выкл. (бит-в-бит с частью 4)
    "gk_n": 30,                # окно волатильности Гармана — Класса в барах ТФ
    "gk_short_min": 0.0,       # шорт только при gk_vol(gk_n) сигнального бара ≥ порога (0 — выкл.)
    # блок H (бриф §2.3, оси шорта 4h), умолчания = выкл.:
    "short_setup": "core",     # core — шорт по триггеру ядра; fb — шорт только «ложный пробой VAH» (тень за VAH на ≥ fb_x·ATR, закрытие внутри, выше средней); or — ядро ИЛИ fb
    "short_setup_rnd": 0,      # плацебо fb-шорта: столько же случайных баров состояния (выше средней, внутри канала) по году пары (сид)
    "pat_short": "off",        # паттерн подтверждения только для шорта (pin | eng | ob | … как pat), окно pat_win_short (−1 → 0); плацебо — confirm_rnd_p
    "htf200_s": "off",         # below — шорт только под дневной EMA200 закрытых дней (лонг без условия); above — зеркало (контроль)
    "wk_s": 0,                 # 1 — шорт только если закрытие последней закрытой недели (пн 00:00 UTC) ниже предыдущей; −1 — зеркало (выше)
    "btc24_s": 0.0,            # k < 0 — шорт только при ходе BTC за 24 ч ≤ k ATR14 BTC (бриф дословно); k > 0 — шорт только при ходе ≥ k (зеркало); 0 — выкл.
    "fund_s_min": -9.0,        # шорт только при последней известной ставке фандинга ≥ порога (доля; −9 — выкл.)
    # блок V2.1 (бриф §2.5): фильтр входа / докупки — через mfilt / add_mf по метрике vtr_cls (0 затухание, 1 без изменений, 2 рост; причинные терцили за 365 дней);
    "vtr_exit": 0,             # 1 — выход всей позиции по open после закрытия бара ТФ, на котором класс тренда объёма = «рост» (причина vtrx)
    # блок X (бриф §2.6): вето входа при флэте мажоров — «ИСТОЧНИК|W|q»: ранг σ часовых лог-доходностей источника за W ч среди 365 дней ≤ q на последнем закрытом часе
    # сигнального бара (MAJ / BTC / ETH — out/c_x/ranks_1h.parquet, GRID_XFLAT; OWN — сама пара, тот же расчёт); "" — выкл.
    "xflat": "",
    "xflat_side": "both",      # стороны, к которым применяется вето: both | long | short
    "xflat_shift": 0,          # плацебо (б): флаг циклически сдвинут внутри каждого года на случайные ≥ 7 сут (сид; один сдвиг для всех пар)
    "add_xflat": "",           # блок X2: докупка запрещена, если на последнем закрытом баре ТФ флаг «ИСТОЧНИК|W|q» поднят; "" — выкл.
    "mfilt2": "",              # V2.1: второй фильтр «[L.|S.]метрика:мин:макс+…» после mfilt опоры (фильтр ширины финалистов остаётся вне плацебо); "" — выкл.
    "mfilt2_rnd": 0,           # плацебо mfilt2: столько же сигналов по году пары, выбранных случайно из сигналов после mfilt (сид); вид плацебо mf2
    "add_ml": "",              # часть 7, X1: ML-вето докупки «abs:<голова лонга>:<голова шорта>:<h>» (прогноз MAE на последнем закрытом баре ТФ > −h); "" — выкл.
    "add_mf_rnd": 0,           # §2.4: плацебо add_mf — бары, разрешённые для докупки, случайны (та же доля по году пары; сид); меняет сделку → в ключе симуляций; вид плацебо amr
    "h_short": "",             # блок H (c·11б → freqtrade): шорт только при «vhf28:мин:макс+htf_age:мин:макс» (`analytics.signals.grid_hrule`, тот же код у движка); "" — выкл.
    # часть 7, цикл 2 (бриф §2.6 п. 3, 28.10): структурное правило «положение в канале узла» g_pos (0 — низ, 1 — верх; `grid_range`, тот же код у движка):
    #   шорт только при g_pos ≥ gpos_s, лонг только при g_pos ≤ 1 − gpos_l (0 — выкл.; NaN — входа нет); последним фильтром после гашения сторон;
    #   gpos_rnd > 0 — плацебо: столько же сигналов по году пары и стороне, выбранных случайно из сигналов узла до правила (сид; вид плацебо gpos)
    "gpos_s": 0.0, "gpos_l": 0.0, "gpos_rnd": 0,
}
SUB_FILTER_RESET = {"vol_min_short": 0.0, "htf200": "off", "htf_dist_l": 0.0, "htf_dist_s": 0.0, "fund": 0, "mfilt": "", "mfilt_rnd": 0, "xfilt": "",
                    "pf_atr_q": 0.0, "pfa_rnd": 0, "sub_rnd": 0, "gk_short_min": 0.0, "htf200_s": "off", "wk_s": 0, "btc24_s": 0.0, "fund_s_min": -9.0,
                    "xflat": "", "xflat_shift": 0, "h_short": "", "gpos_s": 0.0, "gpos_l": 0.0, "gpos_rnd": 0}
# ключи части 4, меняющие СИГНАЛЫ (кэш масок, ключ событий порога ATR % портфеля); плацебо-сиды — тоже сигнальные; часть 5 — gk_n / gk_short_min и оси шорта блока H
P4_SIG_KEYS = ("vol_min_short", "confirm_win_short", "htf200", "htf_dist_l", "htf_dist_s", "pat", "pat_win", "pat_win_short", "fb_x", "confirm_rnd_p",
               "combo", "combo_rnd", "mfilt", "mfilt_rnd", "pf_atr_q", "pf_atr_w", "pf_atr_side", "pfa_rnd", "xfilt", "gk_n", "gk_short_min",
               "short_setup", "short_setup_rnd", "pat_short", "htf200_s", "wk_s", "btc24_s", "fund_s_min", "xflat", "xflat_side", "xflat_shift",
               "mfilt2", "mfilt2_rnd", "h_short", "gpos_s", "gpos_l", "gpos_rnd")
P4_PLC_KEYS = ("confirm_rnd_p", "combo_rnd", "mfilt_rnd", "pfa_rnd", "sub_rnd", "short_setup_rnd", "xflat_shift", "mfilt2_rnd", "gpos_rnd")   # сделка сигнала от них не зависит → вне ключа кэша симуляций
P4_COLS = os.environ.get("GRID_P4_COLS", "") == "1"
LIQ_BUF = 0.05                                              # liquidation_buffer freqtrade по умолчанию
_MMR: Dict[str, float] = {}


def mmr_of(pair: str) -> float:
    """Ставка поддерживающей маржи первого уровня пары (freqtrade берёт уровень по стейку 100–400 USDT → всегда первый); файл GRID_MMR {пара: mmr}, иначе 1 %."""
    if not _MMR:
        path = os.environ.get("GRID_MMR", "")
        if path and os.path.exists(path):
            _MMR.update({k: float(v) for k, v in json.load(open(path)).items()})
        _MMR.setdefault("_default", 0.01)
    return _MMR.get(pair, _MMR["_default"])


def liq_dist(lev: float, mmr: float, side: int) -> float:
    """D(L) — расстояние от средней цены до цены ликвидации в долях цены (формула freqtrade isolated, cum 0, буфер LIQ_BUF)."""
    d = (1.0 + 1.0 / lev) / (1.0 + mmr) - 1.0 if side == -1 else 1.0 - (1.0 - 1.0 / lev) / (1.0 - mmr)
    return (1.0 - LIQ_BUF) * d
PRED_DIRS: List[str] = []                                   # каталоги дампов предсказаний (ось ml); глобально для воркеров
PF_DEFAULT = 100                                            # порог по портфелю по умолчанию (бриф §3: pf100)
CORE_KEYS = tuple(gc.DEFAULTS.keys())
# параметры ядра, меняющие ТАБЛИЦУ индикаторов (пороги состояний / триггер таблицу не меняют — кэш по этим ключам)
BUILD_KEYS = ("n", "tested_bars", "touch_tol", "slope_bars", "atr_long", "quiet_bars", "vdecay_bars", "vpeak", "rank_days",
              "vp_bin", "vp_area", "mean_mode", "cs_h", "cs_drift", "bb_n", "bb_k", "kc_m", "vp_n", "imp_bars", "imp_days", "pause_bars", "nr_bars",
              "atr_n", "mean_n")   # копия _tf (Grid_TF_Compare 15.10): окна во времени — ATR(atr_n), SMA(mean_n); на ВПС2 заменяет grid_stand.py


def norm_node(nd: Dict) -> Dict:
    """Узел = ядро + исполнение с умолчаниями; неизвестные ключи — ошибка."""
    out = dict(gc.DEFAULTS)
    out.update(EXEC_DEFAULTS)
    for k, v in nd.items():
        if k not in out:
            raise KeyError(f"неизвестный параметр узла: {k}")
        out[k] = v
    if out["add_mode"] == "edge":
        out["level_mode"] = "edge"
    return out


def core_key(nd: Dict) -> Tuple:
    """Ключ кэша индикаторов — параметры ядра, меняющие таблицу."""
    return tuple((k, json.dumps(nd[k], sort_keys=True)) for k in BUILD_KEYS)


# ----------------------------------------------------------------------------------------------
# Данные и контекст пары
# ----------------------------------------------------------------------------------------------
def _read(path: str) -> pd.DataFrame:
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.sort_values("date").drop_duplicates("date").reset_index(drop=True)


PHASE = os.environ.get("GRID_PHASE", "")   # джиттер фазы бара (фабрика f1 блок Г): "" — свечи ТФ с диска; "0" / "1" — ТФ собраны из 1h со сдвигом 0 / 1 ч


def resample_tf(h1: pd.DataFrame, tf: str, phase_h: int) -> pd.DataFrame:
    """Свечи ТФ из 1h со сдвигом начала бара на phase_h часов (полные бары: все 1h внутри есть)."""
    g = h1.set_index("date").resample(tf, offset=f"{phase_h}h", label="left", closed="left")
    out = g.agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
    cnt = g["close"].count()
    out = out[cnt == mc.TF_HOURS[tf]].reset_index()
    return out


def load_pair(pair: str, tf: str, data_dir: str) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series]:
    """ТФ-свечи и 1h-свечи на полной регулярной сетке (пропуски → NaN), фандинг на сетке ТФ (как у стенда MR-Range)."""
    base = f"{data_dir}/{pair}_USDT_USDT-"
    h1 = _read(base + "1h-futures.feather")
    tfdf = _read(base + f"{tf}-futures.feather") if PHASE == "" else resample_tf(h1, tf, int(PHASE))
    fund = _read(base + "1h-funding_rate.feather")
    rate_col = "funding_rate" if "funding_rate" in fund.columns else "open"
    fund = fund[["date", rate_col]].rename(columns={rate_col: "rate"})
    t0, t1 = tfdf["date"].iloc[0], tfdf["date"].iloc[-1]
    grid_tf = pd.date_range(t0, t1, freq=tf, tz="UTC")
    tfdf = tfdf.set_index("date").reindex(grid_tf)
    tfdf.index.name = "date"
    grid_1h = pd.date_range(t0, t1 + pd.Timedelta(hours=mc.TF_HOURS[tf] - 1), freq="1h", tz="UTC")
    h1 = h1.set_index("date").reindex(grid_1h)
    h1.index.name = "date"
    rate_tf = fund.set_index("date")["rate"].reindex(grid_tf, method="ffill")
    return tfdf, h1, rate_tf


def build_ctx(pair: str, tf: str, years: List[int], data_dir: str = DATA_DIR) -> Dict:
    """Данные пары, окно лет, 1h-массивы, фандинг; индикаторы считаются по требованию (`indicators_for`)."""
    tfdf, h1, rate_tf = load_pair(pair, tf, data_dir)
    dates = tfdf.index
    yrs = dates.year.values
    first_year = max(years[0], FIRST_YEAR.get(pair, years[0]))
    c_tf = tfdf["close"].values.astype(float)
    valid = np.isfinite(c_tf)
    ll1 = h1["low"].values.astype(float)
    win_1h = (h1.index.year >= first_year) & (h1.index.year <= years[-1])
    win_tf = (yrs >= first_year) & (yrs <= years[-1])
    gap_1h = float(np.isnan(ll1[win_1h]).mean()) if win_1h.any() else 1.0
    gap_tf = float((~valid[win_tf]).mean()) if win_tf.any() else 1.0
    if gap_1h > MAX_GAP_SHARE or gap_tf > MAX_GAP_SHARE:
        raise RuntimeError(f"{pair} {tf}: пропуски данных в окне {first_year}–{years[-1]}: 1h {gap_1h:.1%}, ТФ {gap_tf:.1%}")
    rate_1h = rate_tf.reindex(h1.index, method="ffill")
    cumf = np.nancumsum(np.where(h1.index.hour % 8 == 0, rate_1h.values, 0.0))
    fund_l, fund_s = mc.funding_masks(rate_tf)
    ctx = {"pair": pair, "tf": tf, "data_dir": data_dir, "years": years, "first_year": first_year, "tfdf": tfdf, "dates": dates, "yrs": yrs,
           "allowed": (yrs >= first_year) & (yrs <= years[-1]), "valid": valid,
           "o_tf": tfdf["open"].values.astype(float), "c_tf": c_tf,
           "o1": h1["open"].values.astype(float), "h1": h1["high"].values.astype(float), "l1": ll1, "cumf": cumf,
           "c1": h1["close"].values.astype(float), "dates1": h1.index,              # часть 5, блок X: часовые закрытия пары (флаг собственной волатильности)
           "fund_l": fund_l.values, "fund_s": fund_s.values, "ind_cache": {}, "rate_tf": rate_tf.values.astype(float),   # часть 4: ставка фандинга (колонки P4)
           "h1_t0": int(h1.index[0].value)}                     # блок M2 (P2): начало 1h-сетки пары (часовые ряды плацебо K2′)
    if PRED_DIRS:
        load_preds(ctx, PRED_DIRS)
    return ctx


def load_preds(ctx: Dict, pred_dirs: List[str]) -> None:
    """Дампы предсказаний пары на сетке ТФ стенда: preds[голова], do_predict (общий для дампов — проверка), ref_* / nref_*.
    Нет файла пары — do_predict = 0 на всех барах (в ML-вариантах сигналов нет)."""
    n = len(ctx["dates"])
    preds: Dict[str, np.ndarray] = {}
    dp = None
    for pdir in pred_dirs:
        path = os.path.join(pdir, f"{ctx['pair']}.feather")
        if not os.path.exists(path):
            dp = np.zeros(n)
            continue
        pdf = pd.read_feather(path)
        pdf["date"] = pd.to_datetime(pdf["date"], utc=True)
        pdf = pdf.drop_duplicates("date").set_index("date").reindex(ctx["dates"])
        d1 = pdf["do_predict"].fillna(0.0).values.astype(float)
        if dp is None:
            dp = d1
        elif not np.array_equal(dp, d1):
            raise RuntimeError(f"{ctx['pair']}: do_predict дампов {pred_dirs} различается — популяции несравнимы")
        for c in pdf.columns:
            if c.startswith("&-"):
                preds[c[2:]] = pdf[c].values.astype(float)
            elif c.startswith("ref_") and c not in preds:
                v = pdf[c].values.astype(float)
                preds[c] = v
                preds["n" + c] = -v
    ctx["do_predict"] = dp if dp is not None else np.zeros(n)
    ctx["preds"] = preds


def indicators_for(ctx: Dict, nd: Dict) -> pd.DataFrame:
    """Таблица индикаторов ядра для параметров узла (кэш по параметрам ядра)."""
    key = core_key(nd)
    if key not in ctx["ind_cache"]:
        if len(ctx["ind_cache"]) >= 6:                      # не копить таблицы (≈ 15 МБ каждая)
            ctx["ind_cache"].clear()
        ind = gc.build_indicators(ctx["tfdf"], ctx["tf"], nd)
        ind["g_ema3"] = mc.ema(ctx["tfdf"]["close"], 3)
        ctx["ind_cache"][key] = ind
    return ctx["ind_cache"][key]


# ----------------------------------------------------------------------------------------------
# Часть 4 (бриф Grid_1h4h_P4 §2.1–§2.4): метрики области стоимости, паттерны, дневная EMA200, плацебо-флаги
# ----------------------------------------------------------------------------------------------
P4_METRICS = ("va_w", "vol_rel", "vol_rel30", "vol_conc", "vol_ent", "vol_slope", "vol_tz", "poc_drift", "vol_edge", "g_w", "vol_rank", "atrp_bar",
              "ema200d", "htf_dist", "htf_state", "vtr_reg", "vtr_cls", "vtr_q")    # часть 5: vtr_reg / vtr_cls / vtr_q — блок V2.1
P4_PATS = ("pin", "ppr", "ob", "eng", "tb", "ib", "fb")
P4_HPATS = ("pin", "ppr", "ob", "eng")


def vp_ext(df: pd.DataFrame, hi: pd.Series, lo: pd.Series, atr: pd.Series, n: int, bin_atr: float, area: float) -> Dict[str, np.ndarray]:
    """Профиль объёма как `gc.volume_profile` (те же корзины от нижнего края канала окна, POC, VAL / VAH по ПРЕДЫДУЩИМ n барам) + форма профиля:
    conc — доля объёма в корзинах POC ± 1 к равномерной доле (min(3, nb) / nb); ent — энтропия профиля / log(nb) (0 — всё в одной корзине, 1 — равномерно);
    edge — доля объёма области стоимости в корзинах её крайних четвертей ширины (центр корзины ближе 1/4 ширины к VAL или VAH; < 4 корзин — NaN)."""
    tp = ((df["high"] + df["low"] + df["close"]) / 3.0).values.astype(float)
    vv = df["volume"].values.astype(float)
    hiv, lov, av = hi.values.astype(float), lo.values.astype(float), atr.values.astype(float)
    N = len(tp)
    out = {k: np.full(N, np.nan) for k in ("poc", "val", "vah", "conc", "ent", "edge")}
    for t in range(n, N):
        H, L, a = hiv[t], lov[t], av[t]
        if not (np.isfinite(H) and np.isfinite(L) and np.isfinite(a)) or a <= 0 or H <= L:
            continue
        binw = a * bin_atr
        nb = int((H - L) / binw) + 1
        if nb < 2 or nb > 2000:
            continue
        win_tp = tp[t - n:t]
        win_v = vv[t - n:t]
        okm = np.isfinite(win_tp) & np.isfinite(win_v)
        if not okm.any():
            continue
        idx = np.clip(((win_tp[okm] - L) / binw).astype(int), 0, nb - 1)
        w = np.bincount(idx, weights=win_v[okm], minlength=nb)
        total = w.sum()
        if total <= 0:
            continue
        k = int(np.argmax(w))
        out["poc"][t] = L + (k + 0.5) * binw
        lo_i = hi_i = k
        acc = w[k]
        target = area * total
        while acc < target and (lo_i > 0 or hi_i < nb - 1):
            left = w[lo_i - 1] if lo_i > 0 else -1.0
            right = w[hi_i + 1] if hi_i < nb - 1 else -1.0
            if right > left:
                hi_i += 1
                acc += w[hi_i]
            else:
                lo_i -= 1
                acc += w[lo_i]
        out["val"][t] = L + lo_i * binw
        out["vah"][t] = L + (hi_i + 1) * binw
        out["conc"][t] = (w[max(0, k - 1):k + 2].sum() / total) / (min(3, nb) / nb)
        p = w[w > 0] / total
        out["ent"][t] = float(-(p * np.log(p)).sum() / np.log(nb))
        m = hi_i - lo_i + 1
        if m >= 4:
            pos = (np.arange(lo_i, hi_i + 1) - lo_i + 0.5) / m
            wv = w[lo_i:hi_i + 1]
            sv = wv.sum()
            out["edge"][t] = float(wv[(pos < 0.25) | (pos > 0.75)].sum() / sv) if sv > 0 else np.nan
    return out


def htf_patterns(tf1h: pd.DataFrame, k: int) -> Dict[str, np.ndarray]:
    """Паттерны баров k часов, собранных из 1h по закрытым барам (начало бара кратно k ч от полуночи UTC, неполный бар — NaN): значение бара [S, S + k)
    ставится на 1h-бар S + (k − 1) ч, закрытие которого совпадает с закрытием бара k ч (известно после закрытия, без заглядывания, #20)."""
    from analytics.signals import outside_bar_long, outside_bar_short, pinbar_long, pinbar_short, ppr_long, ppr_short
    g = tf1h[["open", "high", "low", "close"]].resample(f"{k}h", label="left", closed="left")
    hb = g.agg({"open": "first", "high": "max", "low": "min", "close": "last"})
    hb[g["close"].count() != k] = np.nan
    o, h, l, c = hb["open"], hb["high"], hb["low"], hb["close"]
    o1, c1 = o.shift(1), c.shift(1)
    pats = {"pin_l": pinbar_long.compute(hb), "pin_s": pinbar_short.compute(hb), "ppr_l": ppr_long.compute(hb), "ppr_s": ppr_short.compute(hb),
            "ob_l": outside_bar_long.compute(hb), "ob_s": outside_bar_short.compute(hb),
            "eng_l": (c1 < o1) & (c > o) & (c >= o1) & (o <= c1), "eng_s": (c1 > o1) & (c < o) & (c <= o1) & (o >= c1)}
    out = {}
    for name, s in pats.items():
        s = s.fillna(False).astype(bool)
        s.index = s.index + pd.Timedelta(hours=k - 1)
        out[name] = s.reindex(tf1h.index, fill_value=False).values.astype(bool)
    return out


def ema200_dist(ctx: Dict) -> np.ndarray:
    """(close бара − дневная EMA200 закрытых дней) / дневной ATR14 закрытых дней: значение дня D доступно с 00:00 дня D + 1 (как `mc.daily_trend`)."""
    if "_ema200d" not in ctx:
        fr = ctx["tfdf"][["open", "high", "low", "close"]].dropna()
        d = fr.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
        z = pd.DataFrame({"e": mc.ema(d["close"], 200), "ad": mc.atr(d, 14)}).shift(1).reindex(ctx["tfdf"].index, method="ffill")
        ctx["_ema200d"] = ((ctx["tfdf"]["close"] - z["e"]) / z["ad"].replace(0.0, np.nan)).values.astype(float)
    return ctx["_ema200d"]


def p4_table(ctx: Dict, nd: Dict, ind_df: pd.DataFrame) -> Dict[str, np.ndarray]:
    """Метрики области стоимости (окно профиля vp_n узла), паттерны по сторонам, режим старшего ТФ — массивы на сетке ТФ (кэш по параметрам ядра + fb_x)."""
    key = core_key(nd) + (("fb_x", json.dumps(float(nd["fb_x"]))),)
    cache = ctx.setdefault("_p4", {})
    if key in cache:
        return cache[key]
    if len(cache) >= 4:
        cache.clear()
    tf = ctx["tfdf"]
    o, h, l, c, v = (tf[x].astype(float) for x in ("open", "high", "low", "close", "volume"))
    a = ind_df["atr14"].astype(float)
    n = int(nd["n"])
    vp_n = int(nd["vp_n"]) if int(nd["vp_n"]) > 0 else n
    if vp_n == n:
        hi_v, lo_v = ind_df["g_hi"], ind_df["g_lo"]
    else:
        hi_v, lo_v = mc.donchian_prev(tf, vp_n)
    vx = vp_ext(tf, hi_v, lo_v, a, vp_n, float(nd["vp_bin"]), float(nd["vp_area"]))
    bpd = mc.bars_per_day(ctx["tf"])
    T: Dict[str, np.ndarray] = {"_vp_poc": vx["poc"], "_vp_val": vx["val"], "_vp_vah": vx["vah"]}   # сверка с ядром (регрессия s·0)
    T["va_w"] = ((ind_df["g_vah"] - ind_df["g_val"]) / a).values
    mv = v.rolling(vp_n, min_periods=vp_n).mean().shift(1)
    T["vol_rel"] = (mv / v.rolling(365 * bpd, min_periods=90 * bpd).mean().shift(1).replace(0.0, np.nan)).values
    T["vol_rel30"] = (mv / v.rolling(30 * bpd, min_periods=30 * bpd).mean().shift(1).replace(0.0, np.nan)).values
    T["vol_conc"], T["vol_ent"], T["vol_edge"] = vx["conc"], vx["ent"], vx["edge"]
    k3 = max(1, vp_n // 3)
    s_last = v.rolling(k3, min_periods=k3).sum().shift(1)
    s_first = v.rolling(k3, min_periods=k3).sum().shift(vp_n - k3 + 1)
    T["vol_slope"] = (s_last / s_first.replace(0.0, np.nan)).values
    T["vol_tz"] = (((s_last - s_first) / k3) / v.rolling(vp_n, min_periods=vp_n).std().shift(1).replace(0.0, np.nan)).values
    poc = ind_df["g_poc"].astype(float)
    T["poc_drift"] = ((poc - poc.shift(vp_n)) / a).values
    T["g_w"] = ind_df["g_w"].values.astype(float)
    T["vol_rank"] = ind_df["vol_rank_365"].values.astype(float)
    T["atrp_bar"] = ind_df["atr_pct"].values.astype(float)               # ATR % сигнального бара (колонка сделки atr_pct — от цены входа)
    T["htf_dist"] = ind_df["htf_dist"].values.astype(float)
    T["htf_state"] = ind_df["htf_state"].values.astype(float)
    T["ema200d"] = ema200_dist(ctx)
    # часть 5, блок V2.1 (бриф §2.5): тренд объёма по окну области (vtr_reg — наклон МНК объёма окна t − vp_n … t − 1 × vp_n ÷ средний объём окна) и его класс по ПРИЧИННЫМ
    # терцилям — квантили 1/3 и 2/3 vtr_reg всех баров пары за прошлые 365 дней (строго раньше бара, ≥ 90 дней истории): 0 затухание, 1 без изменений, 2 рост; NaN — нет данных
    W = vp_n
    vv = v.values.astype(float)
    xc = np.arange(W, dtype=float) - (W - 1) / 2.0
    num = np.full(len(vv), np.nan)
    num[W - 1:] = np.convolve(np.where(np.isfinite(vv), vv, 0.0), xc[::-1], mode="valid")
    mw = v.rolling(W, min_periods=W).mean().values
    rel = num / float((xc ** 2).sum()) * W / np.where(mw > 0, mw, np.nan)
    rel[pd.Series((~np.isfinite(vv)).astype(float)).rolling(W, min_periods=1).sum().values > 0] = np.nan
    vtr = pd.Series(np.r_[np.nan, rel[:-1]], index=tf.index)
    q1 = vtr.rolling("365D", min_periods=90 * bpd).quantile(1 / 3).shift(1)
    q2 = vtr.rolling("365D", min_periods=90 * bpd).quantile(2 / 3).shift(1)
    cls = np.where(vtr <= q1, 0.0, np.where(vtr <= q2, 1.0, 2.0))
    cls[~(np.isfinite(vtr.values) & np.isfinite(q1.values) & np.isfinite(q2.values))] = np.nan
    T["vtr_reg"], T["vtr_cls"] = vtr.values, cls
    # V2.1: причинный перцентиль vtr_reg бара среди баров пары за последние 365 дней (окно 365 дн. в барах ТФ, ≥ 90 дн.; значение бара известно на его закрытии) — фильтр «без затухания»
    # mfilt «vtr_q:0.333:» (соседи 0.25 / 0.40), «только рост» «vtr_q:0.667:»
    T["vtr_q"] = vtr.reset_index(drop=True).rolling(365 * bpd, min_periods=90 * bpd).rank(pct=True).values
    o1, h1, l1, c1 = o.shift(1), h.shift(1), l.shift(1), c.shift(1)
    rng, rng1 = h - l, h1 - l1
    b, b1 = (c - o).abs(), (o1 - c1).abs()
    ins1 = (h1 < h.shift(2)) & (l1 > l.shift(2))
    fx = float(nd["fb_x"])
    val, vah = ind_df["g_val"].astype(float), ind_df["g_vah"].astype(float)
    pats = {"pin_l": ind_df["pin_l"], "pin_s": ind_df["pin_s"], "ppr_l": ind_df["ppr_l"], "ppr_s": ind_df["ppr_s"], "ob_l": ind_df["ob_l"], "ob_s": ind_df["ob_s"],
            "eng_l": (c1 < o1) & (c > o) & (c >= o1) & (o <= c1), "eng_s": (c1 > o1) & (c < o) & (c <= o1) & (o >= c1),
            "tb_l": (c1 < o1) & (b1 >= 0.6 * rng1) & (c > o) & (b >= 0.6 * rng) & (c >= o1 - 0.2 * b1),
            "tb_s": (c1 > o1) & (b1 >= 0.6 * rng1) & (c < o) & (b >= 0.6 * rng) & (c <= o1 + 0.2 * b1),
            "ib_l": ins1 & (c > h1), "ib_s": ins1 & (c < l1),
            "fb_l": (l <= val - fx * a) & (c >= val), "fb_s": (h >= vah + fx * a) & (c <= vah)}
    for name, s in pats.items():
        T[name] = pd.Series(s).fillna(False).values.astype(bool)
    if ctx["tf"] == "1h":
        for kh in (2, 4):
            for name, arr in htf_patterns(tf, kh).items():
                T[f"h{kh}{name}"] = arr
    cache[key] = T
    return T


def pat_arrays(T: Dict[str, np.ndarray], spec: str) -> Tuple[np.ndarray, np.ndarray]:
    """Колонки паттерна стенда (лонг, шорт): имена через «|» (ИЛИ); any / h<k>any = pin | ppr | ob."""
    n = len(T["pin_l"])
    pl, ps = np.zeros(n, dtype=bool), np.zeros(n, dtype=bool)
    for tok in [t for t in spec.split("|") if t]:
        names = [tok[:-3] + x for x in ("pin", "ppr", "ob")] if tok.endswith("any") else [tok]
        for nm in names:
            if f"{nm}_l" not in T:
                raise ValueError(f"pat {tok}: нет колонки {nm} (h2 / h4 — только 1h)")
            pl |= T[f"{nm}_l"]
            ps |= T[f"{nm}_s"]
    return pl, ps


def rnd_flags(ctx: Dict, real: np.ndarray, seed: int, tag: str, cand: Optional[np.ndarray] = None) -> np.ndarray:
    """Плацебо: столько же случайных флагов, сколько настоящих, в каждом году пары — среди баров cand (по умолчанию все бары с данными); сид — пара · метка · seed."""
    rng = np.random.default_rng(zlib.crc32(f"{ctx['pair']}|{tag}|{int(seed)}".encode()))
    yrs = ctx["yrs"]
    base = ctx["valid"] if cand is None else np.asarray(cand, dtype=bool)
    real = np.asarray(real, dtype=bool)
    out = np.zeros(len(real), dtype=bool)
    for y in np.unique(yrs):
        cy = np.flatnonzero(base & (yrs == y))
        k = int((real & (yrs == y)).sum())
        if k and len(cy):
            out[rng.choice(cy, size=min(k, len(cy)), replace=False)] = True
    return out


def _confirm_win(m: np.ndarray, pat: np.ndarray, w: int, keep: np.ndarray) -> np.ndarray:
    """Подтверждение как в ядре: сетап на текущем баре (w = 0) либо на одном из последних w баров и цена всё ещё на своей стороне средней и внутри канала (keep)."""
    if w > 0:
        m = (pd.Series(m.astype(float)).rolling(w + 1, min_periods=1).max().values > 0.5) & keep
    return m & pat


def mfilt_metric(T: Dict[str, np.ndarray], name: str) -> np.ndarray:
    if name == "poc_drift":
        return np.abs(T["poc_drift"])
    if name not in T:                                            # таблица метрик части 4 (P4_METRICS) или признаков кэша (xcache_table)
        raise ValueError(f"фильтр: неизвестная метрика / признак {name}")
    return T[name]


def xcache_table(ctx: Dict, spec: str) -> Dict[str, np.ndarray]:
    """S2: признаки кэша Feature Lab части 1 пары (GRID_XCACHE/<пара>.feather), выровненные на сетку ТФ стенда по дате начала бара (как gs_tree.py); кэш в контексте пары."""
    names = sorted({(a[2:] if a[:2] in ("L.", "S.") else a).split(":")[0] for a in spec.split("+") if a})
    store = ctx.setdefault("_xcache", {})
    miss = [x for x in names if x not in store]
    if miss:
        base = os.environ.get("GRID_XCACHE", "")
        path = os.path.join(base, f"{ctx['pair']}.feather")
        if not base or not os.path.exists(path):
            raise RuntimeError(f"xfilt: нет кэша признаков {path} (GRID_XCACHE)")
        c = pd.read_feather(path, columns=["date"] + miss)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        c = c.drop_duplicates("date").set_index("date").reindex(ctx["dates"])
        for x in miss:
            store[x] = c[x].values.astype(float)
    return {x: store[x] for x in names}


def mfilt_masks(T: Dict[str, np.ndarray], spec: str, n: int) -> Tuple[np.ndarray, np.ndarray]:
    """Маски фильтра «[L.|S.]метрика:мин:макс+…» (лонг, шорт) по барам; NaN метрики — False."""
    okl, oks = np.ones(n, dtype=bool), np.ones(n, dtype=bool)
    with np.errstate(invalid="ignore"):
        for atom in [x for x in spec.split("+") if x]:
            stag = None
            if atom[:2] in ("L.", "S."):
                stag, atom = atom[0], atom[2:]
            name, mn, mx = (atom.split(":") + ["", ""])[:3]
            if mn == "" and mx == "":
                raise ValueError(f"mfilt: нет границ в {atom}")
            arr = mfilt_metric(T, name)
            c = np.ones(n, dtype=bool)
            if mn != "":
                c &= arr >= float(mn)
            if mx != "":
                c &= arr <= float(mx)
            if stag in (None, "L"):
                okl &= c
            if stag in (None, "S"):
                oks &= c
    return okl, oks


def p4_sig(nd: Dict) -> bool:
    """Включён ли сигнальный ключ части 4, действующий в сырых масках (иначе — путь части 3 бит-в-бит); правило ATR % портфеля — в signals_for."""
    return any(nd[k] != EXEC_DEFAULTS[k] for k in P4_SIG_KEYS if k not in ("pf_atr_q", "pf_atr_w", "pf_atr_side", "pfa_rnd", "fb_x", "gk_n", "xflat_side"))


_XR: Dict[str, pd.DataFrame] = {}


def _hourly_rank(c: pd.Series, w: int) -> pd.Series:
    """Ранг σ часовых лог-доходностей за w ч среди последних 365 дней (как gc_x0.hourly_rank)."""
    r = np.log(c / c.shift(1))
    return r.rolling(w, min_periods=w).std().rolling(365 * 24, min_periods=2000).rank(pct=True)


def xflat_flag(ctx: Dict, spec: str, shift_seed: int = 0) -> np.ndarray:
    """Блок X: флаг «источник во флэте» на сетке ТФ пары — ранг ≤ q на последнем закрытом часе бара ТФ (бар t: час t + ТФ − 1 ч); NaN — флага нет.
    shift_seed > 0 — плацебо (б): ряд флага циклически сдвинут внутри каждого года на случайные ≥ 7 сут (сдвиг одинаков для всех пар — сид без пары)."""
    key = (spec, int(shift_seed))
    cache = ctx.setdefault("_xflat", {})
    if key in cache:
        return cache[key]
    src, w, q = spec.split("|")
    w, q = int(w), float(q)
    rkey = ("rank", src, w)
    if rkey not in cache:
        if src == "OWN":
            rk = _hourly_rank(pd.Series(ctx["c1"], index=ctx["dates1"]), w)
        else:
            if "R" not in _XR:
                path = os.environ.get("GRID_XFLAT", "")
                if not path or not os.path.exists(path):
                    raise RuntimeError(f"xflat: нет файла рангов {path} (GRID_XFLAT, блок X0)")
                R = pd.read_parquet(path)
                R.index = pd.DatetimeIndex(R.index).tz_convert("UTC") if R.index.tz is not None else pd.DatetimeIndex(R.index).tz_localize("UTC")
                _XR["R"] = R
            rk = _XR["R"][f"{src}|{w}"]
        hrs = pd.DatetimeIndex(ctx["dates"]) + pd.Timedelta(hours=mc.TF_HOURS[ctx["tf"]] - 1)
        cache[rkey] = rk.reindex(hrs).values.astype(float)
    with np.errstate(invalid="ignore"):
        f = cache[rkey] <= q
    if shift_seed > 0:
        yrs = ctx["yrs"]
        bpd = mc.bars_per_day(ctx["tf"])
        f = f.copy()
        for y in np.unique(yrs):
            ix = np.flatnonzero(yrs == y)
            n = len(ix)
            if n <= 14 * bpd:
                continue
            k = int(np.random.default_rng(zlib.crc32(f"xflat|{int(y)}|{int(shift_seed)}".encode())).integers(7 * bpd, n - 7 * bpd))
            f[ix] = np.roll(f[ix], k)
    cache[key] = f
    return f


def gk_arr(ctx: Dict, n: int) -> np.ndarray:
    """Часть 5: gk_vol(n) на сетке ТФ пары (`analytics.signals.grid_gk` — та же функция у движка); кэш в контексте пары."""
    from analytics.signals import grid_gk
    cache = ctx.setdefault("_gk", {})
    if n not in cache:
        cache[n] = grid_gk.gk_vol(ctx["tfdf"], n).values.astype(float)
    return cache[n]


def week_dir(ctx: Dict) -> np.ndarray:
    """Блок H: знак изменения закрытия последней ЗАКРЫТОЙ недели (пн 00:00 UTC — пн 00:00) к предыдущей на момент решения (закрытие бара ТФ); NaN — нет данных."""
    if "_wkdir" not in ctx:
        dates = pd.DatetimeIndex(ctx["dates"]).as_unit("ns")       # единица времени индекса может быть ms / µs (pandas 3) — арифметика ниже в нс
        ep = pd.Timestamp("2018-01-01", tz="UTC")                   # понедельник
        wk = 7 * 24 * 3600 * 10 ** 9
        wid = (dates.asi8 - ep.value) // wk
        c = pd.Series(ctx["c_tf"], index=wid).dropna()
        wclose = c.groupby(level=0).last()                         # закрытие недели — последнее закрытие бара ТФ внутри неё
        dec = dates.asi8 + mc.TF_HOURS[ctx["tf"]] * 3600 * 10 ** 9
        last = np.where(dec >= ep.value + (wid + 1) * wk, wid, wid - 1)
        w1 = wclose.reindex(last).values
        w0 = wclose.reindex(last - 1).values
        ctx["_wkdir"] = np.sign(w1 - w0)
    return ctx["_wkdir"]


def btc_ret24(ctx: Dict) -> np.ndarray:
    """Блок H: ход BTC за 24 ч в ATR14 BTC на сетке ТФ (как `gh_market`: (C − C 24 ч назад) / ATR14 — среднее TR за 14 баров ТФ); бар t — по закрытию бара t."""
    if "_btc24" not in ctx:
        b = _read(f"{ctx['data_dir']}/BTC_USDT_USDT-{ctx['tf']}-futures.feather").set_index("date")
        h, l, c = b["high"], b["low"], b["close"]
        tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
        a = tr.rolling(14, min_periods=14).mean()
        k24 = max(1, 24 // mc.TF_HOURS[ctx["tf"]])
        grid = pd.date_range(b.index[0], b.index[-1], freq=ctx["tf"], tz="UTC")
        cg, ag = c.reindex(grid), a.reindex(grid)
        r = (cg - cg.shift(k24)) / ag.replace(0.0, np.nan)
        ctx["_btc24"] = r.reindex(ctx["dates"]).values.astype(float)
    return ctx["_btc24"]


def sig_json(nd: Dict) -> str:
    """Параметры, задающие сигналы узла (ключ кэша масок, битов «ИЛИ» и событий порога ATR % портфеля)."""
    return json.dumps({k: nd[k] for k in CORE_KEYS + ("sides", "fund", "btc_corr_max", "btc_corr_days", "ent_x", "ent_o", "ent_lvl", "ent_k", "ent_seed")
                       + P4_SIG_KEYS}, sort_keys=True, default=str)


def pfa_key(nd: Dict) -> str:
    """Ключ файла событий порога ATR % портфеля: сигналы узла без правила (pf_atr_* и плацебо правила — по умолчанию)."""
    import hashlib
    base = dict(nd, pf_atr_q=0.0, pf_atr_w=100, pf_atr_side="both", pfa_rnd=0)
    return hashlib.md5(sig_json(base).encode()).hexdigest()[:12]


def pfa_events_pair(args: Tuple) -> List[pd.DataFrame]:
    """События порога ATR % портфеля на паре: сигналы узла без правила по всей истории кадра и ATR % (ATR колонки atr14 узла / close) на них."""
    pair, tf, years, data_dir, specs = args
    try:
        ctx = build_ctx(pair, tf, years, data_dir)
    except RuntimeError:
        return []
    out = []
    for key, nd in specs:
        ind_df = indicators_for(ctx, nd)
        el, es = raw_signals(ctx, nd, ind_df, None, window=False)
        idx = np.flatnonzero(el | es)
        atrp = ind_df["atr14"].values.astype(float) / ctx["c_tf"]
        out.append(pd.DataFrame({"key": key, "pair": pair, "t": ctx["dates"].asi8[idx], "atrp": atrp[idx]}))
    return out


def ensure_pfa_events(nodes: List[Dict], tf: str, years: List[int], data_dir: str, out_dir: str, workers: int) -> None:
    """Файлы событий порога ATR % портфеля (все 36 пар, независимо от --pairs) для узлов с pf_atr_q > 0; готовые не пересчитываются."""
    need = {}
    for nd in nodes:
        if float(nd["pf_atr_q"]) > 0:
            key = pfa_key(nd)
            if not os.path.exists(os.path.join(out_dir, "_pfa", f"{key}.feather")):
                need[key] = (key, dict(nd, pf_atr_q=0.0, pf_atr_w=100, pf_atr_side="both", pfa_rnd=0))
    if not need:
        return
    t0 = time.time()
    jobs = [(p, tf, years, data_dir, list(need.values())) for p in PAIRS_ALL]
    parts: List[pd.DataFrame] = []
    if workers > 1:
        with Pool(workers) as pool:
            for r in pool.imap_unordered(pfa_events_pair, jobs):
                parts.extend(r)
    else:
        for j in jobs:
            parts.extend(pfa_events_pair(j))
    allp = pd.concat(parts, ignore_index=True)
    os.makedirs(os.path.join(out_dir, "_pfa"), exist_ok=True)
    for key in need:
        d = allp[allp["key"] == key].drop(columns=["key"]).sort_values(["t", "pair"], kind="stable").reset_index(drop=True)
        d.to_feather(os.path.join(out_dir, "_pfa", f"{key}.feather"))
        print(f"  ATR % портфеля: события {key} — {len(d)} ({d['pair'].nunique()} пар)", flush=True)
    print(f"  события ATR % портфеля за {time.time() - t0:.0f} с", flush=True)


def pfa_gate(ctx: Dict, nd: Dict, ind: pd.DataFrame) -> np.ndarray:
    """Маска правила ATR % портфеля: ATR % сигнального бара > квантили q ATR % последних w событий портфеля строго раньше (NaN порога — входа нет)."""
    q, w = float(nd["pf_atr_q"]), int(nd["pf_atr_w"])
    key = (pfa_key(nd), q, w)
    gcache = ctx.setdefault("_pfa_gate", {})
    if key not in gcache:
        path = os.path.join(ctx["out_dir"], "_pfa", f"{key[0]}.feather")
        thr = pf_threshold_bars(ctx, path, "atrp", q, w, 10)
        atrp = ind["atr14"].values.astype(float) / ctx["c_tf"]
        with np.errstate(invalid="ignore"):
            gcache[key] = atrp > thr
    return gcache[key]


# ----------------------------------------------------------------------------------------------
# Сигналы узла
# ----------------------------------------------------------------------------------------------
def placebo_state(ctx: Dict, nd: Dict, ind: pd.DataFrame, rng: np.random.Generator) -> np.ndarray:
    """Плацебо состояния (бриф §4, §5): случайные флаги с той же долей, что у настоящего состояния, внутри каждого года пары
    (базовые условия — есть канал, ATR > 0 — сохраняются). Проверяет, что фильтр несёт информацию, а не просто режет число сделок."""
    real = gc.state_mask(ind, nd).values
    base_p = dict(nd)
    for k in ("w_min", "w_max", "w_rank_max", "vol_min", "vol_max", "vdecay", "vpeak", "vexp_max", "bbw_max", "bbw_min", "quiet",
              "adx_max", "er_max", "slope_max", "cs_veto", "atr_pct_min"):
        base_p[k] = 0.0 if not isinstance(base_p[k], int) else 0
    base_p["age_min"] = 0
    base_p["box"] = "donch"
    base_p["regime"] = "off"                                 # режимы v3 (va / adx / …) тоже снимаются — иначе плацебо = сам узел
    base = gc.state_mask(ind, base_p).values                 # «любой бар с каналом»
    out = np.zeros(len(real), dtype=bool)
    yrs = ctx["yrs"]
    for y in np.unique(yrs):
        m = (yrs == y) & base
        n_real = int((real & (yrs == y)).sum())
        cand = np.where(m)[0]
        if n_real == 0 or len(cand) == 0:
            continue
        pick = rng.choice(cand, size=min(n_real, len(cand)), replace=False)
        out[pick] = True
    return out


def btc_corr(ctx: Dict, days: int) -> np.ndarray:
    """Корреляция дневных доходностей пары с BTC за `days` ЗАКРЫТЫХ дней на сетке ТФ (бар дня D видит корреляцию по день D−1 включительно).
    Кэш в контексте пары; у самой BTC — 1.0."""
    key = f"_btc_corr_{days}"
    if key not in ctx:
        close_d = ctx["tfdf"]["close"].resample("1D").last()
        btc = _read(f"{ctx['data_dir']}/BTC_USDT_USDT-{ctx['tf']}-futures.feather").set_index("date")["close"].resample("1D").last()
        r, rb = close_d.pct_change(), btc.reindex(close_d.index).pct_change()
        corr = r.rolling(days, min_periods=days // 2).corr(rb).shift(1)
        ctx[key] = corr.reindex(ctx["dates"].floor("D")).values.astype(float)
    return ctx[key]


def placebo_confirm(ctx: Dict, nd: Dict, ind: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """Плацебо подтверждения (фабрика f1 блок Г): колонки паттерна `confirm` (лонг и шорт) заменены случайными флагами с той же долей внутри
    каждого года пары. Проверяет, что паттерн несёт информацию, а не только прореживает сетапы."""
    col_l, col_s = gc.pattern_columns(str(nd["confirm"]))
    out = ind.copy()
    yrs = ctx["yrs"]
    for col in (col_l, col_s):
        real = ind[col].fillna(False).astype(bool).values
        fake = np.zeros(len(real), dtype=bool)
        for y in np.unique(yrs):
            cand = np.where(yrs == y)[0]
            n_real = int(real[cand].sum())
            if n_real == 0 or len(cand) == 0:
                continue
            fake[rng.choice(cand, size=min(n_real, len(cand)), replace=False)] = True
        out[col] = fake
    return out


def signals_for(ctx: Dict, nd: Dict, ind: pd.DataFrame, state_override: Optional[np.ndarray] = None,
                gate_override: Optional[np.ndarray] = None) -> Tuple[np.ndarray, np.ndarray]:
    """Индексы сигнальных баров и стороны (+1 / −1) с учётом состояния, триггера, фандинга, окна лет, взаимного гашения и гейта ML.
    state_override — готовая маска состояния (плацебо); gate_override — готовая маска гейта ML (плацебо ml)."""
    lm, sm = raw_signals(ctx, nd, ind, state_override)
    if float(nd["pf_atr_q"]) > 0:                                # часть 4: правило ATR % портфеля (по сторонам pf_atr_side; плацебо pfa_rnd — та же доля)
        g = pfa_gate(ctx, nd, ind)
        rule_l = str(nd["pf_atr_side"]) in ("both", "long")
        rule_s = str(nd["pf_atr_side"]) in ("both", "short")
        if str(nd["pf_atr_side"]) not in ("both", "long", "short"):
            raise ValueError(f"pf_atr_side {nd['pf_atr_side']}")
        pr = int(nd["pfa_rnd"])
        if rule_l:
            lm = rnd_flags(ctx, lm & g, pr, "pfal", lm) if pr > 0 else lm & g
        if rule_s:
            sm = rnd_flags(ctx, sm & g, pr, "pfas", sm) if pr > 0 else sm & g
    sr = int(nd.get("sub_rnd", 0) or 0)
    if sr > 0:                                                   # часть 4: плацебо фильтров — та же доля из сигналов узла без фильтров
        lb, sb = raw_signals(ctx, dict(nd, **SUB_FILTER_RESET), ind, state_override)
        lm, sm = rnd_flags(ctx, lm, sr, "subl", lb), rnd_flags(ctx, sm, sr, "subs", sb)
    if gate_override is not None:
        if isinstance(gate_override, tuple):                     # часть 7: плацебо ML по сторонам — (маска лонга, маска шорта)
            lm &= gate_override[0]
            sm &= gate_override[1]
        else:
            lm &= gate_override
            sm &= gate_override
    elif str(nd.get("ml", "none")) != "none":
        gate_l, gate_s = ml_gate_sides(ctx, nd, ind)             # без атомов сторон — один гейт части 5 на обе стороны
        lm &= gate_l
        sm &= gate_s
    idx = np.where(lm | sm)[0]
    side = np.where(lm[idx], 1, -1).astype(np.int8)
    return idx, side


def raw_signals(ctx: Dict, nd: Dict, ind: pd.DataFrame, state_override: Optional[np.ndarray] = None,
                window: bool = True) -> Tuple[np.ndarray, np.ndarray]:
    """Маски сигналов лонга и шорта узла без ML (bool по барам); window=False — без окна лет (события порога ML по всей истории кадра).
    Кэш в контексте пары по параметрам сигналов (без state_override) — узлы оси ml одного носителя не пересчитывают маски; возвращаются копии."""
    if state_override is None and ind is ctx["ind_cache"].get(core_key(nd)):   # только каноническая таблица (не плацебо подтверждения)
        skey = (sig_json(nd), window)                            # часть 4: + сигнальные ключи P4_SIG_KEYS (ключ кэша в памяти — выходы не меняет)
        sc = ctx.setdefault("sig_cache", {})
        if skey not in sc:
            sc[skey] = _raw_signals(ctx, nd, ind, None, window)
        lm, sm = sc[skey]
        return lm.copy(), sm.copy()
    return _raw_signals(ctx, nd, ind, state_override, window)


def _raw_signals(ctx: Dict, nd: Dict, ind: pd.DataFrame, state_override: Optional[np.ndarray], window: bool) -> Tuple[np.ndarray, np.ndarray]:
    if p4_sig(nd):                                               # часть 4: отдельная ветка; без ключей части 4 — код части 3 без изменений
        return _raw_signals_p4(ctx, nd, ind, state_override, window)
    st = gc.state_mask(ind, nd).values if state_override is None else state_override
    lm, sm = gc.entry_masks(ctx["tfdf"], ind, nd)
    win = ctx["allowed"] if window else True
    lm, sm = lm.values, sm.values
    if str(nd["ent_x"]) != "off":                                # блок E (P2): триггер стенда
        lm, sm = ent_masks(ctx, nd, ind, lm, sm, st & win)
    lm, sm = lm & st & win, sm & st & win
    if int(nd["fund"]):
        lm &= ctx["fund_l"]
        sm &= ctx["fund_s"]
    both = lm & sm
    lm &= ~both
    sm &= ~both
    if float(nd["btc_corr_max"]) > 0:
        ok = btc_corr(ctx, int(nd["btc_corr_days"])) <= float(nd["btc_corr_max"])   # NaN → False (нет входа)
        lm &= ok
        sm &= ok
    sides = str(nd["sides"])
    if sides == "long":
        sm[:] = False
    elif sides == "short":
        lm[:] = False
    return lm, sm


def _raw_signals_p4(ctx: Dict, nd: Dict, ind: pd.DataFrame, state_override: Optional[np.ndarray], window: bool) -> Tuple[np.ndarray, np.ndarray]:
    """Сырые маски узла с ключами части 4 (порядок как у части 3: триггер → состояние / окно лет → фандинг → гашение → корреляция с BTC; далее
    фильтры части 4 → стороны). Биты сетапов «ИЛИ» (combo) — ctx["_bits"][sig_json] при window=True."""
    tfd = ctx["tfdf"]
    close = tfd["close"].values.astype(float)
    mean, lo, hi = (ind[c].values.astype(float) for c in ("g_mean", "g_lo", "g_hi"))
    n = len(close)
    vms = float(nd["vol_min_short"])
    st = gc.state_mask(ind, dict(nd, vol_min=0.0) if vms > 0 else nd).values if state_override is None else state_override
    win = ctx["allowed"] if window else np.ones(n, dtype=bool)
    T = p4_table(ctx, nd, ind)
    seed_p = int(nd["confirm_rnd_p"])
    conf = str(nd["confirm"])
    ind_k = ind
    if seed_p > 0 and conf != "off":                             # плацебо паттерна ядра: колонки confirm — случайные флаги той же доли по году
        ind_k = ind.copy()
        for col, tg in zip(gc.pattern_columns(conf), ("kl", "ks")):
            ind_k[col] = rnd_flags(ctx, ind[col].fillna(False).values.astype(bool), seed_p, tg)
    lm_s, sm_s = gc.entry_masks(tfd, ind_k, nd)
    lm, sm = lm_s.values.copy(), sm_s.values.copy()
    cws = int(nd["confirm_win_short"])
    if cws >= 0 and conf != "off" and cws != int(nd["confirm_win"]):
        sm = gc.entry_masks(tfd, ind_k, dict(nd, confirm_win=cws))[1].values.copy()
    if str(nd["ent_x"]) != "off":
        lm, sm = ent_masks(ctx, nd, ind, lm, sm, st & win)
    with np.errstate(invalid="ignore"):
        keep_l, keep_s = (close < mean) & (close > lo), (close > mean) & (close < hi)
    pat = str(nd["pat"])
    if pat != "off":                                             # подтверждение паттерном стенда (ядро — confirm off)
        if conf != "off":
            raise ValueError("pat и confirm ядра одновременно")
        pl, ps = pat_arrays(T, pat)
        if seed_p > 0:
            pl, ps = rnd_flags(ctx, pl, seed_p, "pl"), rnd_flags(ctx, ps, seed_p, "ps")
        wl = int(nd["pat_win"])
        ws = int(nd["pat_win_short"]) if int(nd["pat_win_short"]) >= 0 else wl
        lm = _confirm_win(lm, pl, wl, keep_l)
        sm = _confirm_win(sm, ps, ws, keep_s)
    ss = str(nd["short_setup"])
    if ss != "core":                                             # блок H: шорт-сетап «ложный пробой VAH» отдельно (fb) или вместе с ядром (or)
        fbm = np.asarray(T["fb_s"], dtype=bool) & keep_s
        sr = int(nd["short_setup_rnd"])
        if sr > 0:                                               # плацебо: столько же случайных баров состояния выше средней по году пары
            cand = st & win & keep_s
            fbm = rnd_flags(ctx, fbm & cand, sr, "ssr", cand)
        if ss == "fb":
            sm = fbm
        elif ss == "or":
            sm = sm | fbm
        else:
            raise ValueError(f"short_setup {ss}")
    pss = str(nd["pat_short"])
    if pss != "off":                                             # блок H: подтверждение паттерном только для шорта
        _, ps2 = pat_arrays(T, pss)
        if seed_p > 0:
            ps2 = rnd_flags(ctx, ps2, seed_p, "pss")
        sm = _confirm_win(sm, ps2, max(0, int(nd["pat_win_short"])), keep_s)
    combo = str(nd["combo"])
    bits = None
    if combo != "off":                                           # «ИЛИ» сетапов: core — маски выше; прочие — свои триггеры без подтверждения
        toks = [t for t in combo.split("+") if t]
        Ls: List[np.ndarray] = []
        Ss: List[np.ndarray] = []
        for t in toks:
            if t == "core":
                l2, s2 = lm, sm
            elif t == "fb":
                l2, s2 = T["fb_l"] & keep_l, T["fb_s"] & keep_s
            elif t in ("lvlreb", "extc"):
                l2, s2 = ent_masks(ctx, dict(nd, ent_x=t), ind, lm, sm, st & win)
            elif t in gc.TRIGGERS:
                ls_, ss_ = gc.entry_masks(tfd, ind, dict(nd, trigger=t, confirm="off"))
                l2, s2 = ls_.values, ss_.values
            else:
                raise ValueError(f"combo: неизвестный сетап {t}")
            Ls.append(np.asarray(l2, dtype=bool))
            Ss.append(np.asarray(s2, dtype=bool))
        cr = int(nd["combo_rnd"])
        if cr > 0:                                               # плацебо: сетапы кроме первого — случайные бары состояния той же частоты по году
            cand = st & win
            for q in range(1, len(toks)):
                Ls[q] = rnd_flags(ctx, Ls[q] & cand, cr, f"cl{q}", cand)
                Ss[q] = rnd_flags(ctx, Ss[q] & cand, cr, f"cs{q}", cand)
        lm = np.logical_or.reduce(Ls)
        sm = np.logical_or.reduce(Ss)
        bits = (sum(Ls[q].astype(np.int64) << q for q in range(len(toks))), sum(Ss[q].astype(np.int64) << q for q in range(len(toks))))
    lm, sm = lm & st & win, sm & st & win
    if vms > 0:                                                  # ранг ATR % по сторонам: лонг — vol_min, шорт — vol_min_short
        rk = ind["vol_rank_365"].values.astype(float)
        with np.errstate(invalid="ignore"):
            if float(nd["vol_min"]) > 0:
                lm &= rk >= float(nd["vol_min"])
            sm &= rk >= vms
    if int(nd["fund"]):
        lm &= ctx["fund_l"]
        sm &= ctx["fund_s"]
    both = lm & sm
    lm &= ~both
    sm &= ~both
    if float(nd["btc_corr_max"]) > 0:
        ok = btc_corr(ctx, int(nd["btc_corr_days"])) <= float(nd["btc_corr_max"])
        lm &= ok
        sm &= ok
    with np.errstate(invalid="ignore"):
        h2 = str(nd["htf200"])
        if h2 != "off":                                          # сторона по дневной EMA200: with — лонг над / шорт под; against — зеркально
            e = T["ema200d"]
            up, dn = (e > 0, e < 0) if h2 == "with" else ((e < 0, e > 0) if h2 == "against" else (None, None))
            if up is None:
                raise ValueError(f"htf200 {h2}")
            lm &= up
            sm &= dn
        hd = T["htf_dist"]
        kl, ks = float(nd["htf_dist_l"]), float(nd["htf_dist_s"])
        if kl > 0:
            lm &= hd <= -kl
        elif kl < 0:
            lm &= hd > -abs(kl)
        if ks > 0:
            sm &= hd >= ks
        elif ks < 0:
            sm &= hd < abs(ks)
        mf = str(nd["mfilt"])
        if mf:                                                   # фильтр по метрикам сигнального бара; NaN метрики — входа нет
            okl, oks = mfilt_masks(T, mf, n)
            mr = int(nd["mfilt_rnd"])
            if mr > 0:                                           # плацебо: столько же сигналов по году пары, выбранных случайно
                lm, sm = rnd_flags(ctx, lm & okl, mr, "mfl", lm), rnd_flags(ctx, sm & oks, mr, "mfs", sm)
            else:
                lm &= okl
                sm &= oks
        mf2 = str(nd["mfilt2"])
        if mf2:                                                  # часть 5, V2.1: второй фильтр по метрикам (после mfilt опоры); плацебо — та же доля из сигналов после mfilt
            okl2, oks2 = mfilt_masks(T, mf2, n)
            mr2 = int(nd["mfilt2_rnd"])
            if mr2 > 0:
                lm, sm = rnd_flags(ctx, lm & okl2, mr2, "mf2l", lm), rnd_flags(ctx, sm & oks2, mr2, "mf2s", sm)
            else:
                lm &= okl2
                sm &= oks2
        xf = str(nd["xfilt"])
        if xf:                                                   # S2: фильтр по признакам кэша Feature Lab (правила блока T)
            okl, oks = mfilt_masks(xcache_table(ctx, xf), xf, n)
            lm &= okl
            sm &= oks
        gks = float(nd["gk_short_min"])
        if gks > 0:                                              # часть 5: шорт только при GK-волатильности сигнального бара ≥ порога; NaN — входа нет
            sm &= gk_arr(ctx, int(nd["gk_n"])) >= gks
        h2s = str(nd["htf200_s"])
        if h2s != "off":                                         # блок H: шорт под / над дневной EMA200 (лонг без условия)
            if h2s not in ("below", "above"):
                raise ValueError(f"htf200_s {h2s}")
            sm &= (T["ema200d"] < 0) if h2s == "below" else (T["ema200d"] > 0)
        wks = int(nd["wk_s"])
        if wks != 0:                                             # блок H: неделя закрылась ниже (1) / выше (−1) предыдущей
            wd = week_dir(ctx)
            sm &= (wd < 0) if wks > 0 else (wd > 0)
        b24 = float(nd["btc24_s"])
        if b24 != 0:                                             # блок H: ход BTC за 24 ч в ATR (k < 0 — после падения, k > 0 — после роста)
            br = btc_ret24(ctx)
            sm &= (br <= b24) if b24 < 0 else (br >= b24)
        fsm = float(nd["fund_s_min"])
        if fsm > -9:                                             # блок H: фандинг не ниже порога (шорт получает фандинг при ставке > 0)
            sm &= ctx["rate_tf"] >= fsm
        hs = str(nd["h_short"])
        if hs:                                                   # блок H: правило шорта из деревьев (vhf28 / htf_age), тот же код у движка
            from analytics.signals import grid_hrule
            if "_hfeat" not in ctx:
                ctx["_hfeat"] = grid_hrule.features(ctx["tfdf"], ctx["tf"])
            sm &= grid_hrule.short_mask(ctx["_hfeat"], hs)
        xfs = str(nd["xflat"])
        if xfs:                                                  # блок X: вето входа при флэте источника (мажоры / BTC / ETH / сама пара)
            ff = xflat_flag(ctx, xfs, int(nd["xflat_shift"]))
            xsd = str(nd["xflat_side"])
            if xsd in ("both", "long"):
                lm &= ~ff
            if xsd in ("both", "short"):
                sm &= ~ff
        gps, gpl = float(nd["gpos_s"]), float(nd["gpos_l"])
        if gps > 0 or gpl > 0:                                   # часть 7, цикл 2: шорт — из верхней части канала, лонг — из нижней; NaN — входа нет
            gp = ind["g_pos"].values.astype(float)
            okl = gp <= 1.0 - gpl if gpl > 0 else np.ones(n, dtype=bool)
            oks = gp >= gps if gps > 0 else np.ones(n, dtype=bool)
            gr = int(nd["gpos_rnd"])
            if gr > 0:                                           # плацебо: столько же сигналов по году пары и стороне из сигналов до правила
                lm, sm = rnd_flags(ctx, lm & okl, gr, "gpl", lm), rnd_flags(ctx, sm & oks, gr, "gps", sm)
            else:
                lm &= okl
                sm &= oks
    sides = str(nd["sides"])
    if sides == "long":
        sm[:] = False
    elif sides == "short":
        lm[:] = False
    if bits is not None and window:
        ctx.setdefault("_bits", {})[sig_json(nd)] = bits
    return lm, sm


def ent_masks(ctx: Dict, nd: Dict, ind: pd.DataFrame, lm0: np.ndarray, sm0: np.ndarray, valid: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Блок E (P2): маски триггера стенда `ent_x` (лонг, шорт) на закрытом баре t; состояние / окно лет / сторону применяет вызывающий."""
    tf = ctx["tfdf"]
    low, high, close = (tf[c].astype(float) for c in ("low", "high", "close"))
    mean = ind["g_mean"].astype(float).values
    cl = close.values

    def lvlreb() -> Tuple[np.ndarray, np.ndarray]:
        cache = ctx.setdefault("_lvl_cache", {})
        if 0 not in cache:
            cache[0] = glt.level_columns(ctx["dates"], tf["high"].values, tf["low"].values, 0)
        c = cache[0]
        kind, k = str(nd["ent_lvl"]), int(nd["ent_k"])
        ns = {"e20": (20,), "e50": (50,), "both": (20, 50)}[kind]
        mn = low.rolling(k, min_periods=1).min().values
        mx = high.rolling(k, min_periods=1).max().values
        lmask = np.zeros(len(cl), dtype=bool)
        smask = np.zeros(len(cl), dtype=bool)
        for n in ns:
            lv_lo, lv_hi = c[f"lv{n}_lo"], c[f"lv{n}_hi"]
            lmask |= (mn < lv_lo) & (cl > lv_lo)
            smask |= (mx > lv_hi) & (cl < lv_hi)
        return lmask & (cl < mean), smask & (cl > mean)

    def extc() -> Tuple[np.ndarray, np.ndarray]:
        o = int(nd["ent_o"])
        lj, hj = low.shift(2), high.shift(2)
        lmin = low.rolling(o, min_periods=o).min().shift(2)
        hmax = high.rolling(o, min_periods=o).max().shift(2)
        lmask = ((lj <= lmin) & (low.shift(1) > lj) & (low > lj)).values
        smask = ((hj >= hmax) & (high.shift(1) < hj) & (high < hj)).values
        return lmask & (cl < mean), smask & (cl > mean)

    ex = str(nd["ent_x"])
    if ex == "lvlreb":
        return lvlreb()
    if ex == "lvlreb_and":
        l2, s2 = lvlreb()
        return lm0 & l2, sm0 & s2
    if ex == "extc":
        return extc()
    if ex.startswith("randm:"):
        b = ex.split(":", 1)[1]
        bl, bs = (lm0, sm0) if b == "core" else (lvlreb() if b == "lvlreb" else extc())
        rng =np.random.default_rng(zlib.crc32(f"{ctx['pair']}|{int(nd['ent_seed'])}".encode()))
        yrs = ctx["yrs"]
        out = []
        for base in (bl, bs):
            o = np.zeros(len(cl), dtype=bool)
            for y in np.unique(yrs):
                cand = np.flatnonzero(valid & (yrs == y))
                n = int((base & valid & (yrs == y)).sum())
                if n and len(cand):
                    o[rng.choice(cand, size=min(n, len(cand)), replace=False)] = True
            out.append(o)
        return out[0], out[1]
    raise ValueError(f"ent_x {ex}")


# ----------------------------------------------------------------------------------------------
# Ось ml: порог по событиям (по паре / по портфелю) и гейт `grid_gate`
# ----------------------------------------------------------------------------------------------
def parse_ml(ml: str) -> Tuple[str, Dict]:
    """'veto:mae_8:0.4+abs:hold_8:0.5@pf100' → (спецификация grid_gate, опции порога {window, min_events, pf})."""
    from analytics.signals import grid_gate
    spec, _, opt = ml.partition("@")
    o = {"window": grid_gate.WINDOW_DEFAULT, "min_events": grid_gate.MIN_EVENTS_DEFAULT, "pf": PF_DEFAULT}
    for tok in (opt.split(",") if opt else []):
        if tok.startswith("pf"):
            o["pf"] = int(tok[2:])
        elif tok.startswith("w"):
            o["window"] = int(tok[1:])
            o["pf"] = 0
        elif tok.startswith("m"):
            o["min_events"] = int(tok[1:])
        elif tok.startswith("x"):                                # часть 7, X2: флаг режима «мажоры во флэте» для двухступенчатого q атомов сторон (q_выкл/q_вкл)
            o["xflag"] = tok[1:]
        else:
            raise ValueError(f"ось ml: неизвестная опция порога {tok} в {ml}")
    grid_gate.parse_spec(split_side_spec(spec)[0])             # проверка синтаксиса (атомы сторон части 7 — отдельно)
    return spec, o


SIDE_KINDS = {"vetoL": 1, "vetoS": -1, "vetoB": 0}           # часть 7: вето сигналов своей стороны (B — обеих), порог по событиям этой стороны (B — всех)


def split_side_spec(spec: str) -> Tuple[str, List[Tuple[str, str, float]]]:
    """Часть 7: 'veto:a:0.3+vetoL:b:0.2' → ('veto:a:0.3', [('vetoL', 'b', 0.2)]); общая часть — спецификация grid_gate (нет — 'none')."""
    common, side = [], []
    for atom in spec.split("+"):
        p = atom.split(":")
        if p[0] in SIDE_KINDS:
            if len(p) != 3:
                raise ValueError(f"ось ml: атом стороны {atom} — нужно {p[0]}:<голова>:<q>")
            side.append((p[0], p[1], p[2] if "/" in p[2] else float(p[2])))   # X2: «q_выкл/q_вкл» — строкой (две ступени по флагу режима)
        else:
            common.append(atom)
    return ("+".join(common) if common else "none"), side


def quantile_heads_all(spec: str) -> List[Tuple[str, float]]:
    """Головы и квантили всех атомов с порогом по событиям (общие grid_gate + атомы сторон части 7)."""
    from analytics.signals import grid_gate
    common, side = split_side_spec(spec)
    return grid_gate.quantile_heads(common) + [(h, q) for _, h, q in side]


def pf_key(nd: Dict) -> str:
    """Ключ файла событий порога по портфелю: параметры, задающие сигналы узла без ML (ядро, стороны, фандинг, корреляция с BTC) + дампы."""
    import hashlib
    sig = {k: nd[k] for k in CORE_KEYS}
    sig.update({k: nd[k] for k in ("sides", "fund", "btc_corr_max", "btc_corr_days")})
    sig["_pred"] = sorted(os.path.basename(p.rstrip("/")) for p in PRED_DIRS)
    return hashlib.md5(json.dumps(sig, sort_keys=True, default=str).encode()).hexdigest()[:12]


def pf_events_path(out_dir: str, key: str) -> str:
    return os.path.join(out_dir, "_pf", f"{key}.feather")


_PF_CACHE: Dict = {}


def pf_events_pair(args: Tuple) -> List[pd.DataFrame]:
    """События порога по портфелю на паре: сигналы узла без ML по всей истории с do_predict == 1 и баллы всех голов дампа на них."""
    pair, tf, years, data_dir, specs, pred_dirs = args
    from analytics.signals import grid_gate
    global PRED_DIRS
    PRED_DIRS = list(pred_dirs)
    try:
        ctx = build_ctx(pair, tf, years, data_dir)
    except RuntimeError:
        return []
    dp = ctx["do_predict"] == 1.0
    out = []
    for key, nd in specs:
        ind_df = indicators_for(ctx, nd)
        el, es = raw_signals(ctx, nd, ind_df, None, window=False)
        idx = np.flatnonzero((el | es) & dp)
        side_all = np.where(es & ~el, -1, 1).astype(np.int8)
        cols = {"key": key, "pair": pair, "t": ctx["dates"].asi8[idx], "side": side_all[idx]}
        for h in ctx["preds"]:
            try:
                cols[h] = grid_gate.head_score(h, ctx["preds"], side_all)[idx]
            except KeyError:
                continue
        out.append(pd.DataFrame(cols))
    return out


def ensure_pf_events(nodes: List[Dict], tf: str, years: List[int], data_dir: str, out_dir: str, workers: int) -> None:
    """Файлы событий порога по портфелю для узлов с ml-порогом pf (все 36 пар, независимо от --pairs); готовые не пересчитываются."""
    need = {}
    for nd in nodes:
        if str(nd.get("ml", "none")) == "none":
            continue
        spec, o = parse_ml(nd["ml"])
        if o["pf"] > 0 and quantile_heads_all(spec):
            key = pf_key(nd)
            if not os.path.exists(pf_events_path(out_dir, key)):
                need[key] = (key, nd)
    if not need:
        return
    t0 = time.time()
    specs = list(need.values())
    jobs = [(p, tf, years, data_dir, specs, PRED_DIRS) for p in PAIRS_ALL]
    parts: List[pd.DataFrame] = []
    if workers > 1:
        with Pool(workers) as pool:
            for r in pool.imap_unordered(pf_events_pair, jobs):
                parts.extend(r)
    else:
        for j in jobs:
            parts.extend(pf_events_pair(j))
    allp = pd.concat(parts, ignore_index=True)
    os.makedirs(os.path.join(out_dir, "_pf"), exist_ok=True)
    for key in need:
        d = allp[allp["key"] == key].drop(columns=["key"]).sort_values(["t", "pair"], kind="stable").reset_index(drop=True)
        d.to_feather(pf_events_path(out_dir, key))
        print(f"  порог по портфелю: события {key} — {len(d)} ({d['pair'].nunique()} пар)", flush=True)
    print(f"  события порога по портфелю за {time.time() - t0:.0f} с", flush=True)


def pf_threshold_bars(ctx: Dict, path: str, head: str, q: float, window: int, min_events: int, side: int = 0) -> np.ndarray:
    """Порог по портфелю головы на барах пары (в моменты событий; прочие бары — NaN). Часть 7: side ±1 — только события этой стороны (0 — все, как часть 5)."""
    from analytics.signals import grid_gate
    if path not in _PF_CACHE:
        if not os.path.exists(path):
            raise RuntimeError(f"нет файла событий порога по портфелю {path} (ensure_pf_events)")
        _PF_CACHE[path] = pd.read_feather(path)
    k = (path, head, float(q), int(window), int(min_events)) if side == 0 else (path, head, float(q), int(window), int(min_events), int(side))
    if k not in _PF_CACHE:
        ev = _PF_CACHE[path]
        if side != 0:
            ev = ev[ev["side"] == side]
        if head not in ev.columns:
            raise KeyError(f"порог по портфелю: нет головы {head} в {path}")
        _PF_CACHE[k] = grid_gate.portfolio_threshold(ev["t"].to_numpy(), ev[head].to_numpy(dtype=float), q, window, min_events)
    ut, thr = _PF_CACHE[k]
    bt = ctx["dates"].asi8
    pos = np.clip(np.searchsorted(ut, bt), 0, max(len(ut) - 1, 0))
    out = np.full(len(bt), np.nan)
    if len(ut):
        hit = ut[pos] == bt
        out[hit] = thr[pos[hit]]
    return out


def ml_gate_for(ctx: Dict, nd: Dict, ind: pd.DataFrame) -> np.ndarray:
    """Маска допуска гейта ML узла по событиям узла (сигналы без ML по всей истории кадра)."""
    from analytics.signals import grid_gate
    if "preds" not in ctx:
        raise RuntimeError("ось ml без --pred-dir")
    spec, o = parse_ml(nd["ml"])
    key = (nd["ml"], pf_key(nd))
    gcache = ctx.setdefault("gate_cache", {})
    if key not in gcache:
        el, es = raw_signals(ctx, nd, ind, None, window=False)
        thr_ext = None
        if o["pf"] > 0:
            path = pf_events_path(ctx["out_dir"], pf_key(nd))
            thr_ext = {(h, q): pf_threshold_bars(ctx, path, h, q, o["pf"], o["min_events"]) for h, q in grid_gate.quantile_heads(spec)}
        gcache[key] = grid_gate.gate_mask(spec, ctx["preds"], el, es, ctx["do_predict"], window=o["window"], min_events=o["min_events"],
                                          thr_ext=thr_ext)
    return gcache[key]


def ml_gate_sides(ctx: Dict, nd: Dict, ind: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    """Часть 7: маски допуска лонг- и шорт-сигналов. Без атомов сторон — (гейт части 5, тот же гейт) — код части 5 бит-в-бит.
    Атом vetoL / vetoS: на популяции do_predict == 1 вход стороны, если балл головы СТРОГО выше порога (квантиль q событий этой стороны: по портфелю — последние pf
    событий стороны, иначе — по паре, окно window); сигналы другой стороны атом не трогает."""
    from analytics.signals import grid_gate
    spec, o = parse_ml(nd["ml"])
    common, side_atoms = split_side_spec(spec)
    if not side_atoms:
        g = ml_gate_for(ctx, nd, ind)
        return g, g
    if "preds" not in ctx:
        raise RuntimeError("ось ml без --pred-dir")
    key = (nd["ml"], pf_key(nd), "sides")
    gcache = ctx.setdefault("gate_cache", {})
    if key not in gcache:
        g_c = ml_gate_for(ctx, dict(nd, ml=common + (("@" + nd["ml"].partition("@")[2]) if "@" in nd["ml"] else "")), ind) if common != "none" else None
        el, es = raw_signals(ctx, nd, ind, None, window=False)
        dp = np.asarray(ctx["do_predict"], dtype=float) == 1.0
        side_arr = np.where(es & ~el, -1, 1)
        gl_, gs_ = np.ones(len(dp), dtype=bool), np.ones(len(dp), dtype=bool)
        for kind, h, q in side_atoms:
            sv = SIDE_KINDS[kind]
            sc = grid_gate.head_score(h, ctx["preds"], side_arr)

            def thr_of(qq: float) -> np.ndarray:
                if o["pf"] > 0:
                    return np.asarray(pf_threshold_bars(ctx, pf_events_path(ctx["out_dir"], pf_key(nd)), h, qq, o["pf"], o["min_events"], side=sv), dtype=float)
                is_ev = ((el | es) if sv == 0 else (el if sv == 1 else es)) & dp
                return np.asarray(grid_gate.event_threshold(sc, is_ev, qq, o["window"], o["min_events"]), dtype=float)

            if isinstance(q, str):                               # X2: две ступени q по флагу режима на сигнальном баре (флаг — xflat_flag, NaN → выкл.)
                if "xflag" not in o:
                    raise ValueError(f"ось ml: двухступенчатый q {q} без опции @x<источник>|<W>|<q флага>")
                q_off, q_on = (float(x) for x in q.split("/"))
                thr = np.where(xflat_flag(ctx, o["xflag"], 0), thr_of(q_on), thr_of(q_off))
            else:
                thr = thr_of(q)
            with np.errstate(invalid="ignore"):
                # нет прогноза (окно без модели: строк < mr_pool.MIN_TRAIN_ROWS) или порога (событий < min_events) — вход по правилам опоры (бот — так же)
                ok = dp & ((sc > thr) | ~np.isfinite(sc) | ~np.isfinite(thr))
            if kind in ("vetoL", "vetoB"):
                gl_ &= ok
            if kind in ("vetoS", "vetoB"):
                gs_ &= ok
        if g_c is not None:
            gl_ &= g_c
            gs_ &= g_c
        gcache[key] = (gl_, gs_)
    return gcache[key]


# ----------------------------------------------------------------------------------------------
# Симуляция одной сделки (порт семантики движка)
# ----------------------------------------------------------------------------------------------
def _leg_pnl(en: float, ex: float, side: int, j_open: int, j_close: int, cumf: np.ndarray, notional: float) -> float:
    ent = en * (1.0 + side * SLIP)
    exx = ex * (1.0 - side * SLIP)
    jc = min(j_close, len(cumf) - 1)
    jo = min(j_open, len(cumf) - 1)
    return notional * side * (exx / ent - 1.0) - notional * FEE * 2.0 - notional * side * (cumf[jc] - cumf[jo])


def add_levels(ctx: Dict, nd: Dict, ind: pd.DataFrame, i: int, side: int, p0: float, a: float, u: float, lo_i: float, hi_i: float) -> List[float]:
    """Уровни докупок сделки по `level_mode` (от ближнего к дальнему), внутри коридора сигнального бара."""
    mode = str(nd["level_mode"])
    k_max = int(nd["max_adds"])
    if k_max <= 0:
        return []
    edge = lo_i if side == 1 else hi_i
    if mode == "step":
        lv = [p0 - side * float(nd["step"]) * k * u for k in range(1, k_max + 1)]
    elif mode == "edge":
        lv = [edge + side * float(nd["edge_tol"]) * a]
    elif mode == "touch":
        touches = ind["g_lo_touches" if side == 1 else "g_hi_touches"].values[i]
        lv = [edge + side * float(nd["edge_tol"]) * a] if touches >= 2 else []
    elif mode == "swing":
        lv = gc.add_levels_swing(ind, i, int(nd["n"]), p0, side, 0.5 * a, k_max)
    elif mode == "vp":
        lv = gc.hvn_levels(ctx["tfdf"], i, int(nd["n"]), lo_i, a, float(nd["vp_bin"]), p0, side, 0.5 * a, k_max)
    elif mode == "band":
        mid, up = ind["g_bb_mid"].values[i], ind["g_bb_up"].values[i]
        bk = float(nd["bb_k"])
        sd = (up - mid) / bk if np.isfinite(mid) and np.isfinite(up) and bk > 0 else np.nan
        if not (np.isfinite(sd) and sd > 0):
            return []
        lv = [mid - side * (bk + float(nd["step"]) * k) * sd for k in range(1, k_max + 1)]
        lv = [x for x in lv if side * (p0 - x) > 0]                      # только дальше цены входа (иначе докупка сразу)
    else:
        raise ValueError(f"level_mode {mode}")
    # уровень — внутри коридора (за краем — пробой, там стоп)
    return [x for x in lv if (x - edge) * side >= 0][:k_max]


def size_mult(ctx: Dict, nd: Dict, ind: Dict[str, np.ndarray], i: int, side: int = 1) -> float:
    """Множитель стейка сделки по сигнальному бару i: off → 1.0; natri → clip(natr / natr_ref, 0.5, 2) (как `custom_stake_amount` движка;
    natr = ATR14 / close, natr_ref — скользящая медиана natr за 365 д, min 90 д; нет данных → 1.0)."""
    spec = str(nd["size"])
    if spec == "off":
        return 1.0
    if spec == "level":                                              # блок L (P2): множитель по состоянию уровня сигнального бара
        st, _, _ = glt.level_state(ind["_lvl"], i, side, float(ind["atr14"][i]), str(nd["size_lvl"]), float(nd["lvl_near"]))
        v = tuple(float(x) for x in str(nd["size_mult"]).split(","))
        if len(v) != 4:
            raise ValueError(f"size_mult {nd['size_mult']}: нужны 4 множителя")
        return float(v[st])
    if spec != "natri":
        raise ValueError(f"size {spec}")
    if "_natr" not in ctx:
        bpd = mc.bars_per_day(ctx["tf"])
        natr = ind["atr14"] / ctx["c_tf"]
        ctx["_natr"] = natr
        ctx["_natr_ref"] = pd.Series(natr).rolling(365 * bpd, min_periods=90 * bpd).median().values
    cur, ref = ctx["_natr"][i], ctx["_natr_ref"][i]
    if not (np.isfinite(cur) and np.isfinite(ref) and cur > 0 and ref > 0):
        return 1.0
    return float(min(2.0, max(0.5, cur / ref)))


def simulate(ctx: Dict, nd: Dict, ind: Dict[str, np.ndarray], i: int, side: int, trace: Optional[List] = None,
             add_block: Optional[np.ndarray] = None, force_exit_k: Optional[int] = None) -> Optional[Dict]:
    """Сделка по сигналу на баре i: возвращает словарь сделки (или None, если входа нет). trace — список для событий (отладка/сверка).
    add_block — маска 1h-баров пары, на которых докупки запрещены (портфельная пауза П3, m3 §10.2; тейк не запрещается); None — как прежде.
    force_exit_k — плацебо m5: выход всей позиции по open после закрытия бара ТФ force_exit_k (причина plc), если сделка ещё открыта."""
    bpt = mc.TF_HOURS[ctx["tf"]]
    o_tf, c_tf = ctx["o_tf"], ctx["c_tf"]
    o1, h1, l1, cumf = ctx["o1"], ctx["h1"], ctx["l1"], ctx["cumf"]
    n_tf, n1 = len(c_tf), len(o1)
    if i + 1 >= n_tf:
        return None
    p0 = o_tf[i + 1]
    a = ind["atr14"][i]
    hi_i, lo_i, mean_i = ind["g_hi"][i], ind["g_lo"][i], ind["g_mean"][i]
    if not (np.isfinite(p0) and np.isfinite(a) and a > 0 and np.isfinite(hi_i) and np.isfinite(lo_i) and hi_i > lo_i):
        return None
    unit = str(nd["unit"])
    u = a if unit == "atr" else (p0 / 100.0 if unit == "pct" else (hi_i - lo_i) / 2.0)   # pct — 1 % цены входа (уровни ~1 %, v4)
    j0 = (i + 1) * bpt
    if j0 >= n1 or not np.isfinite(o1[j0]):
        return None
    # стоп
    lev = float(nd["lev"]) if float(nd["lev"] or 0) > 0 else LEV    # m5: плечо узла (0 — общее LEV)
    notional = STAKE * lev
    sl_mode = str(nd["sl_mode"])
    if side == -1 and float(nd["sl_short"]) > 0:                     # часть 4: стоп шорта отдельно (0 — как sl)
        nd = dict(nd, sl=float(nd["sl_short"]))
    if sl_mode == "edge":
        stop = (lo_i - float(nd["sl_off"]) * a) if side == 1 else (hi_i + float(nd["sl_off"]) * a)
    elif sl_mode == "pct":                                        # стоп в % цены первого входа (указание пользователя 13.10: стоп ближе к входу)
        stop = p0 * (1.0 - side * float(nd["sl"]) / 100.0)
    elif sl_mode == "atr":
        stop = p0 - side * float(nd["sl"]) * a
    elif sl_mode == "off":                                        # m5 N: стопа движка нет — начальный стоп freqtrade −0.99 маржи от первого входа
        stop = p0 * (1.0 - side * 0.99 / lev)
    elif sl_mode == "va":                                         # m5 S-stop: сглаженная граница области сигнального бара ∓ sl·ATR (заморожен)
        vb = ind["_val_s"][i] if side == 1 else ind["_vah_s"][i]
        if not np.isfinite(vb):
            return None
        stop = vb - side * float(nd["sl"]) * a
    elif sl_mode == "level":                                      # блок L (P2, как m10L §19.4): стоп опоры, ближний стоп у уровня — только ужесточение
        stop = p0 - side * float(nd["sl"]) * a
        lv = glt.stop_level(ind["_lvl"], i, side, a, str(nd["sl_lvl"]), float(nd["lvl_near"]), float(nd["sl_pierce"]))
        ls = lv - side * float(nd["sl_x"]) * a if np.isfinite(lv) else np.nan
        if np.isfinite(ls) and side * (p0 - ls) > 0 and side * (ls - stop) > 0:   # за ценой первого входа и ближе стопа опоры
            stop = ls
    else:
        raise ValueError(f"sl_mode {sl_mode}")
    cap = float(nd.get("sl_cap", 0.0) or 0.0)                        # потолок стопа в % цены первого входа (0 = off): не дальше cap % даже при большом ATR
    if cap > 0 and sl_mode in ("atr", "pct", "level"):
        stop = max(stop, p0 * (1.0 - cap / 100.0)) if side == 1 else min(stop, p0 * (1.0 + cap / 100.0))
    use_liq = bool(int(nd["liq"]))
    d_liq = liq_dist(lev, mmr_of(ctx["pair"]), side) if use_liq else 0.0
    va_x = float(nd["va_exit"])
    val_s_arr = ind.get("_val_s") if side == 1 else ind.get("_vah_s")
    levels = add_levels(ctx, nd, ind["_df"], i, side, p0, a, u, lo_i, hi_i)
    if float(nd["adds_lo_atr"]) > 0 and 100.0 * a / p0 < float(nd["adds_lo_atr"]):   # низкий ATR % — меньше уровней решётки
        levels = levels[:int(nd["adds_lo_max"])]
    hb_bars = int(nd["hb"]) * 3600 // (bpt * 3600) if int(nd["hb"]) > 0 else 0
    k_ts = max(1, hb_bars // 2) if int(nd["ts"]) and hb_bars > 0 else 0
    aux_exit = str(nd["aux_exit"])
    base_exit = str(nd["base_exit"])
    add_cond = str(nd["add_cond"])
    cs_exit, break_exit = int(nd["cs_exit"]), int(nd["break_exit"])
    cs_add = add_cond == "cs_ok"
    ex_adx = float(nd["exit_adx"])
    base_tp = float(nd["base_tp"]) * u
    btp_atr = float(nd["base_tp_atr"]) if side == 1 or float(nd["base_tp_atr_short"]) <= -90 else float(nd["base_tp_atr_short"])
    if btp_atr != 0.0:                                                # часть 4: цель «средняя ± k·ATR сигнального бара» (0 — как часть 3)
        base_tp += btp_atr * a
    aux_tp = float(nd["aux_tp"]) * u
    cs_against = ind["cs_dn"] if side == 1 else ind["cs_up"]
    onset_against = ind.get("_onset_dn" if side == 1 else "_onset_up")   # детекторы старта тренда против позиции (regime_exit)
    addmf_arr = ind.get("_addmf_l" if side == 1 else "_addmf_s")         # часть 4: условие докупки по метрике области (None — выкл.)
    pat_add = add_cond in ("pin", "ppr", "ob", "candle")
    pat_arr = ind.get("_pat_l" if side == 1 else "_pat_s") if pat_add else None
    ext_arr = ind["_low"] if side == 1 else ind["_high"]                  # экстремум закрытого бара ТФ (касание уровня)
    volr = ind["_volr"]
    xv_arr = ind["g_ema3"] if (base_exit == "ema3" or int(nd["xf"]) == 3) else c_tf
    edge = lo_i if side == 1 else hi_i
    mult = float(nd["add_mult"])
    szm = size_mult(ctx, nd, ind, i, side)                            # множитель стейка (size natri / level); off → 1.0
    last_pat = str(nd["last_cond"]) != "off"
    pat2_arr = ind.get("_pat2_l" if side == 1 else "_pat2_s") if last_pat else None
    full_ts = int(nd["full_ts"])
    tgt_mode, tgt_exec, tgt_frozen, tgt_k = str(nd["tgt"]), str(nd["tgt_exec"]), int(nd["tgt_frozen"]), float(nd["tgt_k"])
    split, split_frac, split_re = str(nd["split"]), float(nd["split_frac"]), int(nd["split_re"])
    far_arr = ind.get("g_vah" if side == 1 else "g_val")               # дальняя граница области стоимости (по стороне)
    poc_arr, mean_arr = ind.get("g_poc"), ind["g_mean"]

    def tgt_level(k: int) -> float:
        """Уровень дальней цели по бару k (или сигнальному при tgt_frozen)."""
        kk = i if tgt_frozen else k
        if tgt_mode == "far":
            return float(far_arr[kk])
        if tgt_mode == "poc":
            return float(poc_arr[kk])
        if tgt_mode == "mix":
            return float(mean_arr[kk] + tgt_k * (far_arr[kk] - mean_arr[kk]))
        raise ValueError(f"tgt {tgt_mode}")
    rest_only = False                                                 # после частичного тейка по средней остался только «хвост» (первая нога / доля)
    trail_x, trail_act = float(nd["trail_x"]), float(nd["trail_act"])  # блок E (P2): трейлинг-стоп (0 — выкл.)
    mlx_arr = None                                                    # блок M2, X7: прогноз продолжения режима на барах ТФ
    mlx_thr = float(nd["mlx_thr"] or 0.0)
    if str(nd["mlx_head"] or ""):
        if "preds" not in ctx or str(nd["mlx_head"]) not in ctx["preds"]:
            raise RuntimeError(f"mlx_head {nd['mlx_head']}: нет головы в дампе (--pred-dir)")
        mlx_arr = ctx["preds"][str(nd["mlx_head"])]
    vtr_cls_arr = ind.get("_vtrcls") if int(nd["vtr_exit"]) else None   # часть 5, V2.1: выход при классе «рост» тренда объёма
    best, trailed = np.nan, False
    last_add_k = -1
    legs: List[Tuple[float, int, float]] = [(p0, j0, notional * szm)]   # (цена, 1h-бар открытия, нотионал)
    legs_h: List[str] = []                                            # m5: интервалы закрытых тейком ног «откр:закр:стейк» (часы от j0) — пик маржи
    pnl = 0.0
    n_adds = n_takes = 0
    max_legs = 1
    entries = 1
    last_fill_bar = j0 // bpt
    cs_hit = False
    j = j0
    reason = "end"
    exit_px = np.nan
    while j < n1:
        op = o1[j]
        if not np.isfinite(op):
            j += 1
            continue
        k_closed = j // bpt - 1                                   # последний закрытый бар ТФ
        if j > j0:
            # (1) решётка на open: тейк верхней докупки; если тейка нет — докупка (как в движке: одно действие на свечу)
            did_take = False
            if len(legs) > 1 and aux_exit != "hold":
                top_px, top_j, top_nt = legs[-1]
                target = legs[-2][0] if aux_exit == "prev" else top_px + side * aux_tp
                if side * (op - target) >= 0:
                    pnl += _leg_pnl(top_px, op, side, top_j, j, cumf, top_nt)
                    legs_h.append(f"{top_j - j0}:{j - j0}:{top_nt / lev:.6g}")
                    legs.pop()
                    n_takes += 1
                    last_fill_bar = j // bpt
                    did_take = True
                    if trace is not None:
                        trace.append(("take", j, op, target))
            if (not did_take and len(legs) - 1 < len(levels) and entries < int(nd["max_entries"]) and j // bpt > last_fill_bar
                    and (add_block is None or not add_block[j])):
                level = levels[len(legs) - 1]
                is_last = last_pat and len(legs) - 1 == len(levels) - 1          # последняя нога — по своему паттерну (last_cond)
                if pat_add or is_last:
                    arr = pat2_arr if is_last else pat_arr
                    # подтверждение разворота на уровне: закрытый бар ТФ с паттерном, экстремум которого коснулся уровня; вход по open первой 1h после закрытия
                    ok_add = (j % bpt == 0 and k_closed >= i + 1 and bool(arr[k_closed]) and side * (level - ext_arr[k_closed]) >= 0
                              and (float(nd["add_vol"]) <= 0 or (np.isfinite(volr[k_closed]) and volr[k_closed] >= float(nd["add_vol"]))))
                else:
                    ok_add = side * (level - op) >= 0
                if ok_add and add_cond == "vdecay":
                    ok_add = k_closed >= 0 and np.isfinite(ind["g_quiet"][k_closed]) and ind["g_quiet"][k_closed] <= float(nd["quiet_add"])
                if ok_add and cs_add and cs_hit:
                    ok_add = False
                if ok_add and addmf_arr is not None:                         # часть 4: метрика области последнего закрытого бара ТФ
                    ok_add = k_closed >= 0 and bool(addmf_arr[k_closed])
                if ok_add:
                    nt = notional * szm * (mult ** (len(legs)))
                    legs.append((op, j, nt))
                    entries += 1
                    n_adds += 1
                    max_legs = max(max_legs, len(legs))
                    last_fill_bar = j // bpt
                    last_add_k = j // bpt
                    rest_only = False
                    if trace is not None:
                        trace.append(("add", j, op, level))
            # (2) основной выход по закрытому бару ТФ (только в момент закрытия бара ТФ)
            if j % bpt == 0 and k_closed >= i + 1:
                if cs_against[k_closed]:
                    cs_hit = True
                nbars = k_closed - (i + 1) + 1
                mean_k = mean_i if int(nd["mid_frozen"]) else ind["g_mean"][k_closed]
                if base_exit in ("mean", "ema3"):
                    target = mean_k + side * base_tp if np.isfinite(mean_k) else np.nan
                else:
                    target = p0 + side * base_tp
                xv = xv_arr[k_closed]
                ck = c_tf[k_closed]
                r = None
                hit_mean = bool(np.isfinite(target) and np.isfinite(xv) and side * (xv - target) >= 0)
                if tgt_mode != "mean" and tgt_exec == "close":            # дальняя цель по закрытию ТФ — вся позиция
                    lvl = tgt_level(k_closed)
                    if np.isfinite(lvl) and np.isfinite(ck) and side * (ck - lvl) >= 0:
                        r = "far"
                if r is None and hit_mean:
                    if tgt_mode == "mean":
                        r = "mean"
                    elif split != "off" and not rest_only:
                        # частичный тейк по средней (по open первой 1h после закрытия): докупки или доля; остаток держится до дальней цели
                        if split == "frac":
                            pnl += sum(_leg_pnl(px, op, side, jo, j, cumf, nt * split_frac) for px, jo, nt in legs)
                            legs = [(px, jo, nt * (1.0 - split_frac)) for px, jo, nt in legs]
                            n_takes += 1
                            rest_only = True
                        elif len(legs) > 1:
                            pnl += sum(_leg_pnl(px, op, side, jo, j, cumf, nt) for px, jo, nt in legs[1:])
                            n_takes += len(legs) - 1
                            legs = legs[:1]
                            rest_only = True
                        elif split == "legs_adds":
                            r = "mean"                                    # докупок не было — выход по средней, как у базы
                        else:
                            rest_only = True                              # split legs с одной ногой: держим до дальней цели
                        if rest_only:
                            last_fill_bar = j // bpt
                            if trace is not None:
                                trace.append(("split", j, op, len(legs)))
                    # tgt ≠ mean без split: по средней не выходим — ждём дальнюю цель
                if r is None and rest_only and split_re and np.isfinite(mean_k) and np.isfinite(ck) and side * (ck - mean_k) < 0:
                    r = "re"                                              # остаток: закрытие вернулось за среднюю против позиции
                if r is None:
                    if force_exit_k is not None and k_closed >= force_exit_k:
                        r = "plc"                                         # m5: плацебо — случайный выход
                    elif (va_x >= 0 and val_s_arr is not None and np.isfinite(val_s_arr[k_closed]) and np.isfinite(ck)
                          and side * (ck - (val_s_arr[k_closed] - side * va_x * ind["atr14"][k_closed])) <= 0):
                        r = "vax"                                         # m5 S-exit: закрытие за сглаженной границей на ≥ va_exit·ATR
                    elif onset_against is not None and onset_against[k_closed]:
                        r = "onset"
                    elif cs_exit and cs_hit:
                        r = "cusum"
                    elif break_exit and np.isfinite(ck) and side * (ck - edge) < 0:
                        r = "break"
                    elif ex_adx > 0 and np.isfinite(ind["adx14"][k_closed]) and ind["adx14"][k_closed] >= ex_adx:
                        r = "regime"
                    elif mlx_arr is not None and np.isfinite(mlx_arr[k_closed]) and mlx_arr[k_closed] < mlx_thr:
                        r = "mlx"                                         # блок M2, X7: прогноз «режим сломается»
                    elif vtr_cls_arr is not None and vtr_cls_arr[k_closed] == 2.0:
                        r = "vtrx"                                        # часть 5, V2.1: объём в окне области перешёл в класс «рост»
                    elif k_ts and nbars == k_ts and np.isfinite(ck) and side * (ck - p0) <= 0:
                        r = "ts"
                    elif full_ts and levels and len(legs) - 1 >= len(levels) and last_add_k >= 0 and k_closed - last_add_k + 1 >= full_ts:
                        r = "fullts"
                    elif hb_bars and nbars >= hb_bars:
                        r = "time"
                if r is not None:
                    reason, exit_px = r, op
                    break
        # (2а) блок E (P2): трейлинг-стоп по экстремуму закрытых 1h-баров (известен на open бара j)
        if trail_x > 0 and j > j0:
            xb = h1[j - 1] if side == 1 else l1[j - 1]
            if np.isfinite(xb) and (not np.isfinite(best) or side * (xb - best) > 0):
                best = xb
            if np.isfinite(best) and side * (best - p0) >= trail_act * a:
                ts_px = best - side * trail_x * a
                if side * (ts_px - stop) > 0:
                    stop, trailed = ts_px, True
        # (3) стоп внутри 1h-бара
        lo_j, hi_j = l1[j], h1[j]
        if side == 1 and np.isfinite(lo_j) and lo_j <= stop:
            reason, exit_px = ("trail" if trailed else "stop"), min(op, stop)
            break
        if side == -1 and np.isfinite(hi_j) and hi_j >= stop:
            reason, exit_px = ("trail" if trailed else "stop"), max(op, stop)
            break
        # (3а) m5: ликвидация (freqtrade проверяет её после стопа) — от средней цены открытых ног
        if use_liq:
            amt = sum(nt / px for px, _, nt in legs)
            avg = sum(nt for _, _, nt in legs) / amt
            liq_px = avg * (1.0 - side * d_liq)
            if side == 1 and np.isfinite(lo_j) and lo_j <= liq_px:
                reason, exit_px = "liq", min(op, liq_px)
                break
            if side == -1 and np.isfinite(hi_j) and hi_j >= liq_px:
                reason, exit_px = "liq", max(op, liq_px)
                break
        # (4) дальняя цель касанием 1h-свечи (лимит на уровне последнего закрытого бара ТФ; на баре входа — сигнального): вся позиция
        if tgt_mode != "mean" and tgt_exec == "touch":
            lvl = tgt_level(max(k_closed, i))
            hx = hi_j if side == 1 else lo_j
            if np.isfinite(lvl) and np.isfinite(hx) and side * (hx - lvl) >= 0:
                reason, exit_px = "far", (max(op, lvl) if side == 1 else min(op, lvl))
                break
        j += 1
    if trace is not None:
        trace.append(("exit", j, exit_px, reason))
    if not np.isfinite(exit_px):                                 # конец данных — сделка не закрыта, не учитываем
        return None
    for px, jo, nt in legs:
        pnl += _leg_pnl(px, exit_px, side, jo, j, cumf, nt)
        legs_h.append(f"{jo - j0}:{j - j0}:{nt / lev:.6g}")
    return {"i": int(i), "side": int(side), "j0": int(j0), "jx": int(j), "pnl": float(pnl), "reason": reason, "n_adds": int(n_adds),
            "n_takes": int(n_takes), "max_legs": int(max_legs), "entries": int(entries), "dur_h": int(j - j0),
            "stake_max": float(STAKE * szm * sum(mult ** k for k in range(max_legs))), "p0": float(p0), "stop": float(stop),
            "exit_px": float(exit_px), "move_pct": float(100.0 * side * (exit_px / p0 - 1.0)), "atr_pct": float(100.0 * a / p0),
            "legs_h": ";".join(legs_h)}


def sim_key(nd: Dict) -> str:
    """Ключ кэша симуляций: все параметры узла, кроме ml (сделка сигнала от гейта и цепочки не зависит)."""
    return json.dumps({k: v for k, v in nd.items() if k != "ml" and k not in P4_PLC_KEYS}, sort_keys=True, default=str)   # часть 4: плацебо-сиды — вне ключа


def run_node_pair(ctx: Dict, nd: Dict, node_id: int, state_override: Optional[np.ndarray] = None,
                  ind_override: Optional[pd.DataFrame] = None, sim_cache: Optional[Dict] = None,
                  gate_override: Optional[np.ndarray] = None, forced: Optional[List[Tuple[int, int]]] = None, exit_draw=None) -> List[Dict]:
    """Все сделки узла на паре (цепочка: сигнал берётся, если его бар > бара ТФ выхода предыдущей сделки).
    ind_override — готовая таблица индикаторов (плацебо подтверждения); sim_cache — кэш сделок по (ключ узла без ml, бар, сторона)
    (только без ind_override / state_override); gate_override — готовая маска гейта ML (плацебо ml)."""
    ind_df = indicators_for(ctx, nd) if ind_override is None else ind_override
    idx, side = signals_for(ctx, nd, ind_df, state_override, gate_override)
    use_cache = sim_cache is not None and ind_override is None   # часть 4: и при плацебо состояния — сделка сигнала от маски состояния не зависит
    skey = sim_key(nd) if use_cache else None
    if use_cache and skey in sim_cache.setdefault("_ind", {}):
        ind = sim_cache["_ind"][skey]
        return _chain_trades(ctx, nd, ind, idx, side, node_id, sim_cache, skey, forced, exit_draw)
    cols = ("atr14", "g_hi", "g_lo", "g_mean", "cs_dn", "cs_up", "g_quiet", "adx14", "g_ema3", "g_vah", "g_val", "g_poc")
    ind = {c: ind_df[c].values for c in cols}
    ind["_df"] = ind_df
    # касание уровня — экстремум последних ДВУХ баров ТФ (PPR — трёхсвечной: касание на C1, паттерн закрывается на C2)
    ind["_low"] = ctx["tfdf"]["low"].rolling(2, min_periods=1).min().values.astype(float)
    ind["_high"] = ctx["tfdf"]["high"].rolling(2, min_periods=1).max().values.astype(float)
    ind["_volr"] = ind_df["vol_ratio20"].values.astype(float)
    if str(nd["add_cond"]) in ("pin", "ppr", "ob", "candle"):
        cl, cs = gc.pattern_columns(str(nd["add_cond"]))
        ind["_pat_l"] = ind_df[cl].values.astype(bool)
        ind["_pat_s"] = ind_df[cs].values.astype(bool)
    if str(nd["last_cond"]) != "off":
        cl, cs = gc.pattern_columns(str(nd["last_cond"]))
        ind["_pat2_l"] = ind_df[cl].values.astype(bool)
        ind["_pat2_s"] = ind_df[cs].values.astype(bool)
    rex = str(nd["regime_exit"])
    if rex != "off":                                         # детекторы старта тренда против позиции: OR по токенам
        toks = [t for t in rex.split("+") if t]
        for t in toks:
            if t != "any" and t not in gc.ONSETS:
                raise ValueError(f"regime_exit {t}")
        ind["_onset_dn"] = np.logical_or.reduce([ind_df[f"on_dn_{t}"].values.astype(bool) for t in toks])
        ind["_onset_up"] = np.logical_or.reduce([ind_df[f"on_up_{t}"].values.astype(bool) for t in toks])
    if va_needed(nd):
        ind["_val_s"], ind["_vah_s"] = smooth_va(ctx, nd, ind_df)
    if str(nd["add_mf"]):                                    # часть 4: условие докупки по метрике области (последний закрытый бар ТФ)
        ind["_addmf_l"], ind["_addmf_s"] = mfilt_masks(p4_table(ctx, nd, ind_df), str(nd["add_mf"]), len(ind_df))
        amr = int(nd["add_mf_rnd"])
        if amr > 0:                                          # часть 5, §2.4: плацебо — разрешённые для докупки бары случайны, та же доля по году пары
            ind["_addmf_l"] = rnd_flags(ctx, ind["_addmf_l"], amr, "aml")
            ind["_addmf_s"] = rnd_flags(ctx, ind["_addmf_s"], amr, "ams")
    if str(nd.get("add_ml", "")):                            # часть 7, X1: ML-вето докупки (ноги 2–3) — «abs:<голова лонга>:<голова шорта>:<h>»
        _, hl, hs_, hv = str(nd["add_ml"]).split(":")         # докупка, если прогноз MAE головы на последнем закрытом баре ТФ мельче h ATR (балл > −h);
        if "preds" not in ctx:                                # нет прогноза (окно без модели / вне популяции) — докупка как у опоры
            raise RuntimeError("add_ml без --pred-dir")
        dpm = np.asarray(ctx["do_predict"], dtype=float) == 1.0
        with np.errstate(invalid="ignore"):
            okl = ~(dpm & np.isfinite(ctx["preds"][hl])) | (ctx["preds"][hl] > -float(hv))
            oks = ~(dpm & np.isfinite(ctx["preds"][hs_])) | (ctx["preds"][hs_] > -float(hv))
        amr = int(nd["add_mf_rnd"])
        if amr > 0:                                          # плацебо X1: разрешённые для докупки бары случайны, та же доля по году пары
            okl, oks = rnd_flags(ctx, okl, amr, "xml"), rnd_flags(ctx, oks, amr, "xms")
        ind["_addmf_l"] = okl if "_addmf_l" not in ind else (ind["_addmf_l"] & okl)
        ind["_addmf_s"] = oks if "_addmf_s" not in ind else (ind["_addmf_s"] & oks)
    if int(nd["vtr_exit"]):                                  # часть 5, V2.1: класс тренда объёма (причинные терцили) для выхода «рост объёма»
        ind["_vtrcls"] = p4_table(ctx, nd, ind_df)["vtr_cls"]
    if str(nd["add_xflat"]):                                 # часть 5, X2: докупка запрещена при флаге «мажоры во флэте» на последнем закрытом баре ТФ
        okx = ~xflat_flag(ctx, str(nd["add_xflat"]), 0)
        ind["_addmf_l"] = okx if "_addmf_l" not in ind else (ind["_addmf_l"] & okx)
        ind["_addmf_s"] = okx if "_addmf_s" not in ind else (ind["_addmf_s"] & okx)
    if str(nd["sl_mode"]) == "level" or str(nd["size"]) == "level":   # блок L (P2): уровни E20 / E50 и точка разворота (сдвиг окна — плацебо-уровень)
        cache = ctx.setdefault("_lvl_cache", {})
        sh = int(nd["lvl_shift"] or 0)
        if sh not in cache:
            tf = ctx["tfdf"]
            cache[sh] = glt.level_columns(ctx["dates"], tf["high"].values, tf["low"].values, sh)
        ind["_lvl"] = cache[sh]
    if use_cache:
        sim_cache["_ind"][skey] = ind
    return _chain_trades(ctx, nd, ind, idx, side, node_id, sim_cache if use_cache else None, skey, forced, exit_draw)


def va_needed(nd: Dict) -> bool:
    """m5: нужны ли сглаженные границы области (S-stop / S-exit / перезаход)."""
    return str(nd["sl_mode"]) == "va" or float(nd["va_exit"]) >= 0 or int(nd["reentry"]) > 0


def smooth_va(ctx: Dict, nd: Dict, ind_df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    """m5 §13.2: границы области стоимости для правил ПОСЛЕ входа — окно va_vp_n (0 — vp_n узла) и сглаживание va_smooth:
    off — сырые; ema6 — EMA 6 баров; med12 — скользящая медиана 12 баров; hyst<x> — граница меняется, только если сырая ушла от текущей на ≥ x·ATR14. Всё причинно."""
    vpn = int(nd["va_vp_n"] or 0)
    src = ind_df if vpn <= 0 or vpn == int(nd["vp_n"]) else indicators_for(ctx, dict(nd, vp_n=vpn))
    out = []
    mode = str(nd["va_smooth"])
    atr = src["atr14"].values.astype(float)
    for col in ("g_val", "g_vah"):
        raw = src[col].astype(float)
        if mode == "off":
            v = raw.values
        elif mode.startswith("ema"):
            v = raw.ewm(span=int(mode[3:]), adjust=False).mean().values
        elif mode.startswith("med"):
            v = raw.rolling(int(mode[3:]), min_periods=1).median().values
        elif mode.startswith("hyst"):
            x = float(mode[4:])
            r = raw.values
            v = np.full(len(r), np.nan)
            cur = np.nan
            for t in range(len(r)):
                if np.isfinite(r[t]) and (not np.isfinite(cur) or (np.isfinite(atr[t]) and abs(r[t] - cur) >= x * atr[t])):
                    cur = r[t]
                v[t] = cur
        else:
            raise ValueError(f"va_smooth {mode}")
        out.append(np.asarray(v, dtype=float))
    return out[0], out[1]


def _chain_trades(ctx: Dict, nd: Dict, ind: Dict, idx: np.ndarray, side: np.ndarray, node_id: int, sim_cache: Optional[Dict],
                  skey: Optional[str], forced: Optional[List[Tuple[int, int]]] = None, exit_draw=None) -> List[Dict]:
    """Цепочка сделок по сигналам (одна позиция на пару); сделка сигнала — из кэша или `simulate`.
    m5: перезаход (reentry W > 0) — после выхода stop / liq / vax первое закрытие ТФ внутри сглаженной области в окне W ч (бар > бара выхода) открывает сделку той же
    стороны от этого бара, если раньше не пришёл сигнал (re = 1); forced — плацебо перезахода: список (бар, сторона) случайных входов (re = 2; занятая пара — вход
    переносится на первый свободный бар); exit_draw(tr) → бар ТФ случайного выхода или None — плацебо выходов (пересимуляция с force_exit_k).
    Без перезахода и плацебо — прежняя цепочка бит-в-бит."""
    bpt = mc.TF_HOURS[ctx["tf"]]
    trades: List[Dict] = []
    last_exit_bar = -1
    cache = sim_cache.setdefault(skey, {}) if sim_cache is not None else None
    W, rmax = int(nd["reentry"]), int(nd["reentry_max"])
    c_tf = ctx["c_tf"]
    n_tf = len(c_tf)
    val_s, vah_s = ind.get("_val_s"), ind.get("_vah_s")
    fq = sorted(forced or [])
    fi = 0
    t = 0
    pending: Optional[Tuple[int, int, int]] = None                 # (бар, сторона, глубина) кандидата перезахода
    while True:
        while t < len(idx) and int(idx[t]) <= last_exit_bar:
            t += 1
        cands = []
        if t < len(idx):
            cands.append((int(idx[t]), 0))
        if pending is not None:
            cands.append((pending[0], 1))
        if fi < len(fq):
            if fq[fi][0] <= last_exit_bar:                         # пара занята — случайный вход на первый свободный бар
                fq[fi] = (last_exit_bar + 1, fq[fi][1])
            cands.append((fq[fi][0], 2))
        if not cands:
            break
        bar, kind = min(cands)
        if kind == 0:
            i, s, depth = bar, int(side[t]), 0
            t += 1
        elif kind == 1:
            i, s, depth = bar, pending[1], pending[2]
        else:
            i, s, depth = bar, fq[fi][1], rmax
            fi += 1
        pending = None
        if i + 1 >= n_tf:
            continue
        if cache is not None:
            ck = (i, s)
            if ck not in cache:
                cache[ck] = simulate(ctx, nd, ind, i, s)
            tr0 = cache[ck]
            tr = dict(tr0) if tr0 is not None else None
        else:
            tr = simulate(ctx, nd, ind, i, s)
        if tr is None:
            continue
        if exit_draw is not None:
            kf = exit_draw(tr)
            if kf is not None:
                tr2 = simulate(ctx, nd, ind, i, s, force_exit_k=kf)
                tr = tr2 if tr2 is not None else tr
        last_exit_bar = tr["jx"] // bpt
        tr["node"] = node_id
        tr["pair"] = ctx["pair"]
        tr["year"] = int(ctx["dates"][min(tr["jx"] // bpt, len(ctx["dates"]) - 1)].year)
        tr["open"] = ctx["dates"][i + 1]
        tr["re"] = int(kind)
        trades.append(tr)
        if W > 0 and depth < rmax and tr["reason"] in ("stop", "liq", "vax") and val_s is not None:
            k1 = min((tr["jx"] + W) // bpt - 1, n_tf - 2)
            bnd = val_s if s == 1 else vah_s
            for k in range(last_exit_bar + 1, k1 + 1):
                if np.isfinite(c_tf[k]) and np.isfinite(bnd[k]) and s * (c_tf[k] - bnd[k]) >= 0:
                    pending = (k, s, depth + 1)
                    break
    return trades


PLACEBO_DD = False                     # --placebo-dd (итерация 10, 14.10): дневной P&L розыгрышей IS → просадка и Σ / DD по розыгрышу
DD_T0 = pd.Timestamp("2022-01-01", tz="UTC")
DD_DAYS = (pd.Timestamp("2026-01-01", tz="UTC") - DD_T0).days     # дни IS 2022–2025 (день закрытия сделки, как maxDD `gl_digest`)
IS_YEARS_DD = (2022, 2023, 2024, 2025)
# фабрика Grid_1h4h_P2, блок M2 (бриф §2.3, приёмка ML по K2′): GRID_PLC_K2E=1 — в плацебо ml по каждому розыгрышу (и по реальному гейту) копятся часовые ряды IS
# (закрытый P&L по часу выхода, нереализованный P&L ног по open следующего часа, маржа ног) → out/<tag>/placebo_k2e.csv: DD эквити, пик маржи, K2′ = пик + 2 × DD эквити,
# доход на K2′ (как gl_m7_pf.equity / gp_concur); выкл. — прежнее поведение.
PLACEBO_K2E = os.environ.get("GRID_PLC_K2E", "") == "1"
K2E_H = int((pd.Timestamp("2026-01-01", tz="UTC") - DD_T0).total_seconds() // 3600)


def _k2e_add(ctx: Dict, trades: List[Dict], acc: Tuple[np.ndarray, np.ndarray, np.ndarray], d: int) -> None:
    """Блок M2: часовые ряды сделок IS одной цепочки в строку d накопителей (закрытый P&L — приращение, нереализованный — уровень, маржа — приращение)."""
    real_inc, unr, mg_inc = acc
    o1 = ctx["o1"]
    n1 = len(o1)
    off = int((ctx["h1_t0"] - DD_T0.value) // (3600 * 10 ** 9))      # глобальный час = off + индекс 1h-бара пары
    for tr in trades:
        if tr["year"] not in IS_YEARS_DD:
            continue
        gx = off + int(tr["jx"])
        if 0 <= gx < K2E_H:
            real_inc[d, gx] += tr["pnl"]
        lh = tr.get("legs_h") or ""
        if not lh:
            continue
        j0 = int(tr["j0"])
        for leg in lh.split(";"):
            x, y, s = leg.split(":")
            ja, jb = j0 + int(x), j0 + int(y)
            s = float(s)
            ga, gb = off + ja, off + jb
            if 0 <= ga < K2E_H:
                mg_inc[d, ga] += s
            if 0 <= gb < K2E_H:
                mg_inc[d, gb] -= s
            if jb <= ja or ja >= n1 or not np.isfinite(o1[ja]) or o1[ja] <= 0:
                continue
            px = o1[ja]
            hs = np.arange(ja, min(jb, n1 - 1))
            g = off + hs
            ok = (g >= 0) & (g < K2E_H)
            if not ok.any():
                continue
            cl = o1[hs[ok] + 1]                                      # закрытие часа ≈ open следующего часа
            unr[d, g[ok]] += np.nan_to_num(s * LEV / px * (cl - px) * int(tr["side"])).astype(np.float32)


def ml_placebo_pair(ctx: Dict, nd: Dict, k: int, draws: int, seed: int, sim_cache: Dict):
    """Плацебо оси ml (контроль (а) брифа): доля допущенных гейтом событий (сигналы узла в окне лет с do_predict == 1) по году пары;
    в розыгрыше каждый ДЕНЬ пары допускается с этой вероятностью на популяции do_predict == 1; дальше — та же цепочка (кэш сделок).
    Возвращает массив [розыгрыш, год окна (ctx years), (N, Σ, прибыль, убыток)] — суммируется по парам в main (память).
    При PLACEBO_DD — пару (массив, дневной P&L [розыгрыш, день IS] по дню закрытия сделки, float32); розыгрыши те же (ГСЧ не меняется)."""
    ind_df = indicators_for(ctx, nd)
    lm, sm = raw_signals(ctx, nd, ind_df)
    dp = ctx["do_predict"] == 1.0
    ev = (lm | sm) & dp
    side_mode = bool(split_side_spec(parse_ml(nd["ml"])[0])[1])  # часть 7: атомы сторон — доли и розыгрыши отдельно по сторонам
    if side_mode:
        gate_l, gate_s = ml_gate_sides(ctx, nd, ind_df)
        gate = gate_l
    else:
        gate = ml_gate_for(ctx, nd, ind_df)
    yrs = ctx["yrs"]
    share = {}
    for y in np.unique(yrs[ev]) if ev.any() else []:
        m = ev & (yrs == y)
        share[int(y)] = float((gate & m).sum() / m.sum())
    p_bar = np.array([share.get(int(y), 0.0) for y in yrs])
    if side_mode:                                                  # доли допущенных событий по году пары и стороне (сторона без атома — доля 1, popул. как у гейта)
        p_side = []
        for sig, g in ((lm, gate_l), (sm, gate_s)):
            evs = sig & dp
            sh = {int(y): float((g & evs & (yrs == y)).sum() / max((evs & (yrs == y)).sum(), 1)) for y in np.unique(yrs[evs])} if evs.any() else {}
            p_side.append(np.array([sh.get(int(y), 0.0) for y in yrs]))
    days = ((ctx["dates"] - pd.Timestamp("2000-01-01", tz="UTC")).days).values
    uday, inv = np.unique(days, return_inverse=True)
    rng = np.random.default_rng(seed)
    nd_p = dict(nd)
    nd_p["ml"] = "base_dp"
    yl = list(ctx["years"])
    ypos = {y: i for i, y in enumerate(range(yl[0], yl[-1] + 1))}
    res = np.zeros((draws, len(ypos), 4))
    daily = np.zeros((draws, DD_DAYS), dtype=np.float32) if PLACEBO_DD else None
    k2e = tuple(np.zeros((draws + 1, K2E_H), dtype=np.float32) for _ in range(3)) if PLACEBO_K2E else None
    if k2e is not None:                                            # строка draws — реальный гейт узла
        _k2e_add(ctx, run_node_pair(ctx, nd, k, sim_cache=sim_cache), k2e, draws)
    t0_ns = DD_T0.value
    if side_mode:
        kinds = {kd for kd, _, _ in split_side_spec(parse_ml(nd["ml"])[0])[1]}
        has_l, has_s = bool(kinds & {"vetoL", "vetoB"}), bool(kinds & {"vetoS", "vetoB"})
        if split_side_spec(parse_ml(nd["ml"])[0])[0] != "none":
            raise ValueError("плацебо ML части 7: общий атом вместе с атомами сторон не поддержан")
    for d in range(draws):
        if side_mode:                                              # часть 7: розыгрыш по дням на каждой стороне; сторона без атома — без вето (как гейт)
            r_l, r_s = rng.random(len(uday))[inv], rng.random(len(uday))[inv]
            keep_l = dp & (r_l < p_side[0]) if has_l else np.ones(len(dp), dtype=bool)
            keep_s = dp & (r_s < p_side[1]) if has_s else np.ones(len(dp), dtype=bool)
            trs_d = run_node_pair(ctx, nd_p, k, sim_cache=sim_cache, gate_override=(keep_l, keep_s))
        else:
            keep = dp & (rng.random(len(uday))[inv] < p_bar)
            trs_d = run_node_pair(ctx, nd_p, k, sim_cache=sim_cache, gate_override=keep)
        if k2e is not None:
            _k2e_add(ctx, trs_d, k2e, d)
        for tr in trs_d:
            yi = ypos.get(tr["year"])
            if yi is None:                                         # выход после окна лет — вне сводки (как год вне --years у реальных сделок)
                continue
            p = tr["pnl"]
            res[d, yi, 0] += 1
            res[d, yi, 1] += p
            if p > 0:
                res[d, yi, 2] += p
            else:
                res[d, yi, 3] -= p
            if daily is not None and tr["year"] in IS_YEARS_DD:
                di = int((tr["open"].value + int(float(tr["dur_h"]) * 3600 * 10 ** 9) - t0_ns) // (86400 * 10 ** 9))
                daily[d, min(max(di, 0), DD_DAYS - 1)] += p
    if k2e is not None:                                            # блок M2: словарь (ключи res / daily / k2e) — разбирает run_pair
        return {"res": res, "daily": daily, "k2e": k2e}
    return (res, daily) if daily is not None else res


def k2e_summary(k2e_acc: Dict[int, List[np.ndarray]], draws: int, out_dir: str) -> None:
    """Блок M2: по узлу и розыгрышу (строка draws — реальный гейт) — USDT/год IS, DD эквити, пик маржи, K2′, доход на K2′; p50 / p95 розыгрышей и перцентиль факта →
    out/<tag>/placebo_k2e.csv (строки розыгрышей) и placebo_k2e_sum.csv."""
    rows, summ = [], []
    for k in sorted(k2e_acc):
        real_inc, unr, mg_inc = (np.asarray(x, dtype=np.float64) for x in k2e_acc[k])
        for r in range(real_inc.shape[0]):
            eq = np.cumsum(real_inc[r]) + unr[r]
            peak = np.maximum.accumulate(np.concatenate([[0.0], eq]))[1:]
            dde = float((peak - eq).max())
            mrg = float(np.cumsum(mg_inc[r]).max())
            usd = float(real_inc[r].sum()) / 4.0
            k2e = mrg + 2.0 * dde
            rows.append({"node": k, "draw": -1 if r == draws else r, "usd_y": usd, "DDe": dde, "mrg": mrg, "K2e": k2e,
                         "ret_K2e": 100.0 * usd / k2e if k2e > 0 else float("nan")})
        df = pd.DataFrame([x for x in rows if x["node"] == k])
        real = df[df["draw"] == -1].iloc[0]
        pl = df[df["draw"] >= 0]
        summ.append({"node": k, "ret_K2e": real["ret_K2e"], "p50": float(pl["ret_K2e"].quantile(0.5)), "p95": float(pl["ret_K2e"].quantile(0.95)),
                     "pct": float(100 * (pl["ret_K2e"] < real["ret_K2e"]).mean()), "usd_y": real["usd_y"], "usd_p50": float(pl["usd_y"].median()),
                     "DDe": real["DDe"], "DDe_p50": float(pl["DDe"].median()), "mrg": real["mrg"]})
        print(f"  K2′ узел {k}: факт {real['ret_K2e']:.1f} % · плацебо p50 {summ[-1]['p50']:.1f} / p95 {summ[-1]['p95']:.1f} % → перцентиль {summ[-1]['pct']:.0f}")
    pd.DataFrame(rows).to_csv(os.path.join(out_dir, "placebo_k2e.csv"), index=False)
    pd.DataFrame(summ).to_csv(os.path.join(out_dir, "placebo_k2e_sum.csv"), index=False)


def pair_seed(pair: str) -> int:
    """Номер пары для сида плацебо: порядок универсума; пара вне универсума (ETH/BTC m5) — crc32 имени."""
    import zlib
    return PAIRS_ALL.index(pair) if pair in PAIRS_ALL else zlib.crc32(pair.encode()) % 997


def m5_placebo_pair(ctx: Dict, nd: Dict, k: int, kind: str, draws: int, seed: int, sim_cache: Dict, real: List[Dict]):
    """Плацебо m5 (бриф §13.2 / §13.3), формат как `ml_placebo_pair` с дневным P&L (→ placebo_dd.csv):
    exit — опора без правила S (S-exit: va_exit −1; S-stop: стоп 3.5 ATR носителя), в розыгрыше каждая сделка с вероятностью p (доля сделок пары, закрытых правилом;
           для S-stop — прирост доли стопов против опоры) закрывается в случайный закрытый бар ТФ между входом и её выходом;
    reentry — опора без перезахода + столько же случайных входов той же стороны в случайные бары ТФ тех же лет пары, сколько было перезаходов."""
    bpt = mc.TF_HOURS[ctx["tf"]]
    rng = np.random.default_rng(seed)
    yl = list(ctx["years"])
    ypos = {y: i for i, y in enumerate(range(yl[0], yl[-1] + 1))}
    res = np.zeros((draws, len(ypos), 4))
    daily = np.zeros((draws, DD_DAYS), dtype=np.float32)
    t0_ns = DD_T0.value
    n_real = max(1, len(real))
    exit_draw_factory = None
    forced_years: List[Tuple[int, int]] = []
    if kind == "exit":
        if float(nd["va_exit"]) >= 0:
            nd_b = dict(nd, va_exit=-1.0)
            p = sum(1 for tr in real if tr["reason"] == "vax") / n_real
        else:
            nd_b = dict(nd, sl_mode="atr", sl=3.5)
            base = run_node_pair(ctx, nd_b, k, sim_cache=sim_cache)
            p = max(0.0, (sum(1 for tr in real if tr["reason"] == "stop") - sum(1 for tr in base if tr["reason"] == "stop")) / n_real)

        def exit_draw_factory(r: np.random.Generator):
            def _f(tr: Dict) -> Optional[int]:
                lo_k, hi_k = tr["i"] + 1, tr["jx"] // bpt
                if hi_k <= lo_k or r.random() >= p:
                    return None
                return int(r.integers(lo_k, hi_k))
            return _f
    elif kind == "reentry":
        nd_b = dict(nd, reentry=0)
        forced_years = [(tr["year"], tr["side"]) for tr in real if tr.get("re") == 1]
    else:
        raise ValueError(f"placebo kind {kind}")
    yrs = ctx["yrs"]
    ok_bar = ctx["allowed"] & ctx["valid"]
    for d in range(draws):
        forced = None
        if forced_years:
            forced = []
            for y, s in forced_years:
                cand = np.where(ok_bar & (yrs == y))[0]
                if len(cand):
                    forced.append((int(rng.choice(cand)), int(s)))
        trs = run_node_pair(ctx, nd_b, k, sim_cache=sim_cache, forced=forced,
                            exit_draw=exit_draw_factory(rng) if exit_draw_factory is not None else None)
        for tr in trs:
            yi = ypos.get(tr["year"])
            if yi is None:
                continue
            pnl = tr["pnl"]
            res[d, yi, 0] += 1
            res[d, yi, 1] += pnl
            if pnl > 0:
                res[d, yi, 2] += pnl
            else:
                res[d, yi, 3] -= pnl
            if tr["year"] in IS_YEARS_DD:
                di = int((tr["open"].value + int(float(tr["dur_h"]) * 3600 * 10 ** 9) - t0_ns) // (86400 * 10 ** 9))
                daily[d, min(max(di, 0), DD_DAYS - 1)] += pnl
    return res, daily


# ----------------------------------------------------------------------------------------------
# Ступень F: события без цепочки, одна нога, исход «средняя / слом / барьер» (векторно)
# ----------------------------------------------------------------------------------------------
def facts_for(ctx: Dict, nd: Dict) -> pd.DataFrame:
    """Для каждого события (сигнал узла, без цепочки) — исход одной ноги в горизонте hb: средняя по закрытию ТФ раньше, слом (стоп за краем)
    раньше, либо барьер. Возвращает таблицу событий (год, сторона, исход, бары до исхода, ход до средней в ATR)."""
    ind_df = indicators_for(ctx, nd)
    idx, side = signals_for(ctx, nd, ind_df)
    if len(idx) == 0:
        return pd.DataFrame()
    bpt = mc.TF_HOURS[ctx["tf"]]
    o_tf, c_tf, o1, h1, l1 = ctx["o_tf"], ctx["c_tf"], ctx["o1"], ctx["h1"], ctx["l1"]
    atr, hi, lo, mean = (ind_df[c].values for c in ("atr14", "g_hi", "g_lo", "g_mean"))
    hb_bars = int(nd["hb"]) // bpt
    rows = []
    n1 = len(o1)
    for t in range(len(idx)):
        i = int(idx[t])
        s = int(side[t])
        if i + 1 + hb_bars >= len(c_tf):
            continue
        p0, a = o_tf[i + 1], atr[i]
        if not (np.isfinite(p0) and np.isfinite(a) and a > 0):
            continue
        stop = (lo[i] - float(nd["sl_off"]) * a) if s == 1 else (hi[i] + float(nd["sl_off"]) * a)
        j0 = (i + 1) * bpt
        jend = min(j0 + hb_bars * bpt, n1)
        if s == 1:
            hit = np.where(l1[j0:jend] <= stop)[0]
        else:
            hit = np.where(h1[j0:jend] >= stop)[0]
        d_stop = int(hit[0]) if len(hit) else 10 ** 9
        ks = np.arange(i + 1, i + 1 + hb_bars)
        # цель: средняя сигнального бара (mid_frozen 1) либо текущая средняя закрытого бара (0) — как в движке
        tgt = (np.full(len(ks), mean[i]) if int(nd["mid_frozen"]) else mean[ks]) + (s * float(nd["base_tp"]) * a)
        touch = np.where((s * (c_tf[ks] - tgt) >= 0) & np.isfinite(tgt) & np.isfinite(c_tf[ks]))[0]
        k_mean = int(touch[0]) + 1 if len(touch) else 10 ** 9      # число закрытых баров до выхода
        off_mean = k_mean * bpt                                    # 1h-бар исполнения выхода (open после закрытия)
        if d_stop < off_mean and d_stop < hb_bars * bpt:
            res, bars = "stop", d_stop / bpt
            px = min(o1[j0 + d_stop], stop) if s == 1 else max(o1[j0 + d_stop], stop)
        elif k_mean <= hb_bars:
            res, bars = "mean", float(k_mean)
            px = o1[min(j0 + off_mean, n1 - 1)]
        else:
            res, bars = "time", float(hb_bars)
            px = o1[min(j0 + hb_bars * bpt, n1 - 1)]
        if not np.isfinite(px):
            continue
        gain = s * (px - p0) / a - 2.0 * FEE / (a / p0)            # реализованный ход в ATR за вычетом комиссии (0.06 % × 2 в ATR)
        rows.append({"pair": ctx["pair"], "year": int(ctx["dates"][i].year), "side": s, "res": res, "bars": bars, "gain": float(gain),
                     "dev": float((mean[i] - c_tf[i]) * s / a), "stop_atr": float((p0 - stop) * s / a)})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------
# Узлы, запуск, сводки
# ----------------------------------------------------------------------------------------------
def make_nodes(base: Dict, grid: Dict, nodes_file: Optional[str]) -> List[Dict]:
    if nodes_file:
        raw = json.load(open(nodes_file))
    elif grid:
        keys = list(grid.keys())
        raw = [dict(base, **dict(zip(keys, vals))) for vals in itertools.product(*[grid[k] for k in keys])]
    else:
        raw = [dict(base)]
    return [norm_node(r) for r in raw]


P4_TRADE_COLS = list(P4_METRICS) + ["fund_rate"] + [f"p_{x}" for x in P4_PATS] + [f"p_h{k}{x}" for k in (2, 4) for x in P4_HPATS] + \
    ["hour", "dow", "dev_atr", "mfe_atr", "mae_atr", "o_brk24", "o_brk48", "setup"] + \
    ["gk30", "gk8", "btc24", "wk_dir", "xr_MAJ50", "xr_BTC50", "xr_OWN50"] + \
    ["g_pos"]                                                    # часть 7, цикл 2: положение в канале узла на сигнальном баре (разложение правила gpos)


def p4_trade_cols(ctx: Dict, nd: Dict, trs: List[Dict]) -> None:
    """Часть 4 (GRID_P4_COLS): у каждой сделки — метрики области, режим, фандинг и флаги паттернов (сторона сделки) на сигнальном баре i, час / день недели
    сигнального бара, глубина сетапа (средняя − close) / ATR × сторона, MFE / MAE сделки в ATR сигнального бара (по 1h-барам от входа до выхода включительно),
    исход «закрытие ТФ вне области стоимости сигнального бара в ближайшие 24 / 48 ч» (+1 выше VAH, −1 ниже VAL, 0 — нет), биты сетапов «ИЛИ»."""
    ind_df = indicators_for(ctx, nd)
    T = p4_table(ctx, nd, ind_df)
    bits = ctx.get("_bits", {}).get(sig_json(nd)) if str(nd["combo"]) != "off" else None
    a_arr, mean_arr = ind_df["atr14"].values.astype(float), ind_df["g_mean"].values.astype(float)
    val_arr, vah_arr = ind_df["g_val"].values.astype(float), ind_df["g_vah"].values.astype(float)
    gpos_arr = ind_df["g_pos"].values.astype(float)
    c_tf, h1, l1 = ctx["c_tf"], ctx["h1"], ctx["l1"]
    bpt = mc.TF_HOURS[ctx["tf"]]
    n_tf = len(c_tf)
    gk30, gk8 = gk_arr(ctx, 30), gk_arr(ctx, 8)                  # часть 5: GK-волатильность сигнального бара (квантили сигналов, деревья блока H)
    btc24, wkd = btc_ret24(ctx), week_dir(ctx)                   # блок H: ход BTC за 24 ч в ATR, знак последней закрытой недели
    xr = {}                                                      # блок X: ранги σ MAJ / BTC (W 50) и самой пары на последнем закрытом часе сигнального бара
    if os.environ.get("GRID_XFLAT") and os.path.exists(os.environ["GRID_XFLAT"]):
        for xs in ("MAJ", "BTC", "OWN"):
            xflat_flag(ctx, f"{xs}|50|0.3", 0)
            xr[xs] = ctx["_xflat"][("rank", xs, 50)]
    for tr in trs:
        i, s = int(tr["i"]), int(tr["side"])
        for m in P4_METRICS:
            tr[m] = float(T[m][i])
        tr["gk30"], tr["gk8"] = float(gk30[i]), float(gk8[i])
        tr["g_pos"] = float(gpos_arr[i])
        tr["btc24"], tr["wk_dir"] = float(btc24[i]), float(wkd[i])
        for xs in ("MAJ", "BTC", "OWN"):
            tr[f"xr_{xs}50"] = float(xr[xs][i]) if xs in xr else float("nan")
        tr["fund_rate"] = float(ctx["rate_tf"][i])
        sfx = "_l" if s == 1 else "_s"
        for x in P4_PATS:
            tr[f"p_{x}"] = int(T[x + sfx][i])
        for k in (2, 4):
            for x in P4_HPATS:
                arr = T.get(f"h{k}{x}{sfx}")
                tr[f"p_h{k}{x}"] = int(arr[i]) if arr is not None else -1
        d = ctx["dates"][i]
        tr["hour"], tr["dow"] = int(d.hour), int(d.dayofweek)
        a = a_arr[i]
        tr["dev_atr"] = float((mean_arr[i] - c_tf[i]) * s / a) if a > 0 else float("nan")
        j0, jx = int(tr["j0"]), int(tr["jx"])
        hh, ll = h1[j0:jx + 1], l1[j0:jx + 1]
        p0 = float(tr["p0"])
        if a > 0 and np.isfinite(hh).any():
            hmax, lmin = float(np.nanmax(hh)), float(np.nanmin(ll))
            tr["mfe_atr"] = (hmax - p0) / a if s == 1 else (p0 - lmin) / a
            tr["mae_atr"] = (p0 - lmin) / a if s == 1 else (hmax - p0) / a
        else:
            tr["mfe_atr"] = tr["mae_atr"] = float("nan")
        for hz in (24, 48):
            kk = c_tf[i + 1: min(i + 1 + hz // bpt, n_tf)]
            res = 0
            if np.isfinite(val_arr[i]) and np.isfinite(vah_arr[i]):
                out_ = np.flatnonzero((kk > vah_arr[i]) | (kk < val_arr[i]))
                if len(out_):
                    res = 1 if kk[out_[0]] > vah_arr[i] else -1
            tr[f"o_brk{hz}"] = res
        tr["setup"] = int(bits[0][i] if s == 1 else bits[1][i]) if bits is not None else 0


def run_pair(args: Tuple) -> Dict:
    pair, tf, years, nodes, facts, data_dir, placebo, seed, pkind, *rest = args
    global PRED_DIRS, PLACEBO_DD
    if rest:                                                     # ось ml: глобальные значения процесса-воркера (forkserver не наследует main)
        PRED_DIRS = list(rest[0])
    if len(rest) > 2:
        PLACEBO_DD = bool(rest[2])
    t0 = time.time()
    try:
        ctx = build_ctx(pair, tf, years, data_dir)
    except RuntimeError as e:
        return {"pair": pair, "error": str(e)}
    ctx["out_dir"] = rest[1] if len(rest) > 1 else OUT_DIR
    out = {"pair": pair, "trades": [], "facts": [], "placebo": [], "placebo_ml": {}}
    trades: List[Dict] = []
    sim_cache: Dict = {}
    for k, nd in enumerate(nodes):
        if facts:
            f = facts_for(ctx, nd)
            if not f.empty:
                f["node"] = k
                out["facts"].append(f)
        else:
            trs_k = run_node_pair(ctx, nd, k, sim_cache=sim_cache)
            if P4_COLS and trs_k:                                # часть 4: признаки сигнального бара и MFE / MAE (до плацебо — биты «ИЛИ» реального узла)
                trs_k = [dict(tr) for tr in trs_k]
                p4_trade_cols(ctx, nd, trs_k)
            trades.extend(trs_k)
            if placebo > 0 and pkind in ("pat", "combo", "mfilt", "pfa", "sub", "ssr", "auto", "xsh", "mf2", "amr", "gpos"):   # часть 4: розыгрыши сидом ключа-плацебо (сделки сигналов — из общего кэша)
                if pkind == "auto":                              # часть 5, блок H: вид плацебо по оси узла (fb-шорт → ssr; паттерн → pat; иначе — фильтры sub)
                    pkey = ("short_setup_rnd" if str(nd["short_setup"]) != "core" else
                            ("confirm_rnd_p" if str(nd["pat_short"]) != "off" or str(nd["pat"]) != "off" else "sub_rnd"))
                else:
                    pkey = {"pat": "confirm_rnd_p", "combo": "combo_rnd", "mfilt": "mfilt_rnd", "pfa": "pfa_rnd", "sub": "sub_rnd", "ssr": "short_setup_rnd",
                            "xsh": "xflat_shift", "mf2": "mfilt2_rnd", "amr": "add_mf_rnd", "gpos": "gpos_rnd"}[pkind]
                for d in range(placebo):
                    nd_d = dict(nd)
                    nd_d[pkey] = 1000 + d
                    for tr in run_node_pair(ctx, nd_d, k, sim_cache=sim_cache):
                        out["placebo"].append({"node": k, "draw": d, "year": tr["year"], "side": tr["side"], "pnl": tr["pnl"]})
            elif placebo > 0 and pkind in ("exit", "reentry"):
                applies = (float(nd["va_exit"]) >= 0 or str(nd["sl_mode"]) == "va") if pkind == "exit" else int(nd["reentry"]) > 0
                if applies:
                    r_pl = m5_placebo_pair(ctx, nd, k, pkind, placebo, seed + 1000 * k + pair_seed(pair), sim_cache, trs_k)
                    out["placebo_ml"][k] = r_pl[0]
                    out.setdefault("placebo_dd", {})[k] = r_pl[1]
            elif placebo > 0 and pkind == "ml":
                if str(nd.get("ml", "none")) not in ("none", "base_dp"):
                    r_pl = ml_placebo_pair(ctx, nd, k, placebo, seed + 1000 * k + PAIRS_ALL.index(pair), sim_cache)
                    if isinstance(r_pl, dict):                   # блок M2 (GRID_PLC_K2E): часовые ряды розыгрышей — отдельным ключом
                        out.setdefault("placebo_k2e", {})[k] = r_pl["k2e"]
                        if r_pl["daily"] is not None:
                            out.setdefault("placebo_dd", {})[k] = r_pl["daily"]
                        r_pl = r_pl["res"]
                    if isinstance(r_pl, tuple):                  # --placebo-dd: дневной P&L розыгрышей — отдельным ключом (суммируется в main и снимается)
                        out["placebo_ml"][k] = r_pl[0]
                        out.setdefault("placebo_dd", {})[k] = r_pl[1]
                    else:
                        out["placebo_ml"][k] = r_pl
            elif placebo > 0:
                ind_df = indicators_for(ctx, nd)
                for d in range(placebo):
                    rng = np.random.default_rng(seed + 1000 * k + d)
                    if pkind == "confirm":
                        trs = run_node_pair(ctx, nd, k, None, placebo_confirm(ctx, nd, ind_df, rng))
                    else:                                        # часть 4: сделки сигналов — из общего кэша (те же числа, быстрее)
                        trs = run_node_pair(ctx, nd, k, placebo_state(ctx, nd, ind_df, rng), sim_cache=sim_cache)
                    for tr in trs:
                        out["placebo"].append({"node": k, "draw": d, "year": tr["year"], "side": tr["side"], "pnl": tr["pnl"]})   # часть 4: + сторона
    if trades:                                                   # компактно: DataFrame на пару (сотни узлов × тысячи сделок не влезают списками словарей)
        cols = ["node", "pair", "side", "year", "open", "i", "jx", "pnl", "reason", "n_adds", "n_takes", "max_legs",
                "entries", "dur_h", "stake_max", "p0", "stop", "exit_px", "move_pct", "atr_pct"]
        if M5_COLS:                                              # m5: перезаход и интервалы ног (пик маржи) — только по флагу (--m5-cols), прежние выходы бит-в-бит
            cols += ["re", "legs_h"]
        if P4_COLS:                                              # часть 4: признаки сигнального бара (GRID_P4_COLS=1)
            cols += P4_TRADE_COLS
        out["trades"] = pd.DataFrame(trades)[cols]
    out["sec"] = time.time() - t0
    return out


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def summarize(trades: pd.DataFrame, nodes: List[Dict], years: List[int], out_dir: str) -> None:
    """summary.csv (узел × год × сторона/обе: N, WR, Σ, PF, ног/сделку, маржа), pairs.csv (узел × пара × год: N, Σ, PF), nodes.csv."""
    rows = []
    for k in range(len(nodes)):
        t = trades[trades["node"] == k]
        for side_name, tt in (("both", t), ("long", t[t["side"] == 1]), ("short", t[t["side"] == -1])):
            for y in years + ["all"]:
                ty = tt if y == "all" else tt[tt["year"] == y]
                if ty.empty:
                    rows.append({"node": k, "side": side_name, "year": y, "N": 0})
                    continue
                dd = 0.0
                if y == "all" and not ty.empty:
                    d = ty.groupby(ty["open"].dt.floor("D"))["pnl"].sum().sort_index().cumsum()
                    dd = float((d.cummax().clip(lower=0) - d).max())
                rows.append({"node": k, "side": side_name, "year": y, "N": len(ty), "WR": round(100 * (ty["pnl"] > 0).mean(), 1),
                             "sum": round(ty["pnl"].sum(), 1), "PF": round(pf(ty["pnl"]), 3), "legs": round(ty["max_legs"].mean(), 2),
                             "stop_share": round(100 * (ty["reason"] == "stop").mean(), 1), "maxDD": round(dd, 1),
                             "med_h": float(ty["dur_h"].median())})
    pd.DataFrame(rows).to_csv(os.path.join(out_dir, "summary.csv"), index=False)
    pr = trades.groupby(["node", "pair", "year"])["pnl"].agg(N="size", sum="sum", PF=pf).reset_index()
    pr.to_csv(os.path.join(out_dir, "pairs.csv"), index=False)
    nodes_csv(nodes, out_dir)


def nodes_csv(nodes: List[Dict], out_dir: str) -> None:
    """nodes.csv; колонка ml — только при включённой оси (регрессия nodes.csv бит-в-бит)."""
    any_ml = any(str(n.get("ml", "none")) != "none" for n in nodes)
    nd = pd.DataFrame([{"node": k, **{kk: json.dumps(v) if isinstance(v, (dict, list)) else v for kk, v in n.items()
                                     if kk != "ml" or any_ml}} for k, n in enumerate(nodes)])
    nd.to_csv(os.path.join(out_dir, "nodes.csv"), index=False)


def print_summary(out_dir: str, nodes: List[Dict], years: List[int], base: Dict) -> None:
    """Таблица узлов: отличия от базы, PF по годам (обе стороны), Σ, мин PF, доля стопов, ног/сделку, maxDD."""
    s = pd.read_csv(os.path.join(out_dir, "summary.csv"))
    print(f"\n{'узел':>4} | {'отличие от базы':38s} | {'PF ' + ' / '.join(str(y) for y in years):28s} | {'мин':>5} | {'Σ':>8} | {'N':>6} | стоп% | ног | maxDD")
    for k, nd in enumerate(nodes):
        diff = {kk: v for kk, v in nd.items() if base.get(kk, gc.DEFAULTS.get(kk, EXEC_DEFAULTS.get(kk))) != v}
        desc = ", ".join(f"{kk}={v}" for kk, v in diff.items())[:38] or "база"
        both = s[(s["node"] == k) & (s["side"] == "both")]
        pfs = [both[both["year"].astype(str) == str(y)]["PF"].values for y in years]
        pfs = [float(v[0]) if len(v) and not np.isnan(v[0]) else float("nan") for v in pfs]
        al = both[both["year"] == "all"]
        if al.empty or al["N"].values[0] == 0:
            print(f"{k:>4} | {desc:38s} | нет сделок")
            continue
        al = al.iloc[0]
        print(f"{k:>4} | {desc:38s} | {' / '.join(f'{v:.2f}' for v in pfs):28s} | {np.nanmin(pfs):5.2f} | {al['sum']:8.0f} | {int(al['N']):6d} | "
              f"{al['stop_share']:5.1f} | {al['legs']:.2f} | {al['maxDD']:.0f}")


def ml_placebo_summary(results: List[Dict], trades: pd.DataFrame, nodes: List[Dict], years: List[int], draws: int, out_dir: str) -> None:
    """Сводка плацебо ml: по узлу и году (и IS = все годы окна) — реальные N / Σ / PF против p50 / p95 розыгрышей и перцентиль."""
    acc: Dict[int, np.ndarray] = {}
    for res in results:
        for k, arr in (res.get("placebo_ml") or {}).items():
            acc[k] = arr if k not in acc else acc[k] + arr
    if not acc:
        return
    rows = []
    is_years = [y for y in years if 2022 <= y <= 2025]           # IS линии Grid; 2026 — отдельная строка (один взгляд)
    ypos = {y: i for i, y in enumerate(years)}
    for k in sorted(acc):
        t = trades[trades["node"] == k]
        arr = acc[k]
        for y in years + ["IS"]:
            tt = t[t["year"].isin(is_years)] if y == "IS" else t[t["year"] == y]
            sl = arr[:, [ypos[x] for x in is_years], :].sum(axis=1) if y == "IS" else arr[:, ypos[y], :]
            g = pd.DataFrame(sl, columns=["n", "sum", "gp", "gl"])
            pf_d = np.where(g["gl"] > 0, g["gp"] / g["gl"].clip(lower=1e-9), np.nan)
            real_sum = float(tt["pnl"].sum())
            gl_r = float(-tt.loc[tt["pnl"] < 0, "pnl"].sum())
            real_pf = float(tt.loc[tt["pnl"] > 0, "pnl"].sum() / gl_r) if gl_r > 0 else float("nan")
            rows.append({"node": int(k), "ml": nodes[int(k)].get("ml"), "period": y, "n_real": len(tt), "n_plc": float(g["n"].mean()),
                         "sum_real": round(real_sum, 1), "sum_p50": round(float(g["sum"].quantile(0.5)), 1), "sum_p95": round(float(g["sum"].quantile(0.95)), 1),
                         "sum_rank": round(float((g["sum"] < real_sum).mean()), 3), "pf_real": round(real_pf, 3),
                         "pf_p50": round(float(np.nanmedian(pf_d)), 3), "pf_p95": round(float(np.nanpercentile(pf_d, 95)), 3),
                         "pf_rank": round(float(np.nanmean(pf_d < real_pf)), 3), "draws": draws})
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(out_dir, "placebo_ml.csv"), index=False)
    print(f"\nПлацебо ml ({draws} розыгрышей, случайное вето той же доли по паре и году, блоки — сутки):")
    print(df.to_string(index=False))


def ml_placebo_dd_summary(results: List[Dict], dd_acc: Dict[int, np.ndarray], trades: pd.DataFrame, nodes: List[Dict], years: List[int],
                          draws: int, out_dir: str) -> None:
    """--placebo-dd: по узлу — факт и распределение розыгрышей по Σ IS / maxDD IS (дневной P&L по дню закрытия, 2022–2025, как `gl_digest`)
    и по мин. PF года IS: p50 / p95 и перцентиль факта; maxDD p50 розыгрышей. Выход out/<tag>/placebo_dd.csv."""
    acc: Dict[int, np.ndarray] = {}
    for res in results:
        for k, arr in (res.get("placebo_ml") or {}).items():
            acc[k] = arr if k not in acc else acc[k] + arr
    ypos = {y: i for i, y in enumerate(years)}
    is_years = [y for y in years if y in IS_YEARS_DD]
    rows = []
    for k in sorted(dd_acc):
        arr = acc[k][:, [ypos[y] for y in is_years], :]
        s_is = arr[:, :, 1].sum(axis=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            pf_y = np.where(arr[:, :, 3] > 0, arr[:, :, 2] / np.where(arr[:, :, 3] > 0, arr[:, :, 3], 1.0), np.nan)
        pfmin = np.nanmin(pf_y, axis=1)
        cum = np.cumsum(dd_acc[k].astype(np.float64), axis=1)
        dd = (np.maximum.accumulate(cum, axis=1).clip(min=0) - cum).max(axis=1)
        sd = np.where(dd > 0, s_is / np.where(dd > 0, dd, 1.0), np.nan)
        t = trades[(trades["node"] == k) & trades["year"].isin(is_years)]
        ex = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
        dser = t.groupby(ex.dt.floor("D"))["pnl"].sum().sort_index().cumsum()
        dd_r = float((dser.cummax().clip(lower=0) - dser).max()) if len(dser) else 0.0
        s_r = float(t["pnl"].sum())
        pf_r = []
        for y in is_years:
            ty = t[t["year"] == y]["pnl"]
            gl_ = float(-ty[ty < 0].sum())
            pf_r.append(float(ty[ty > 0].sum() / gl_) if gl_ > 0 else float("nan"))
        pfmin_r = float(np.nanmin(pf_r)) if np.isfinite(pf_r).any() else float("nan")
        sd_r = s_r / dd_r if dd_r > 0 else float("nan")
        rows.append({"node": int(k), "ml": nodes[int(k)].get("ml"), "n_real": len(t), "n_plc": round(float(arr[:, :, 0].sum(axis=1).mean()), 1),
                     "sum_real": round(s_r, 1), "dd_real": round(dd_r, 1), "dd_p50": round(float(np.nanmedian(dd)), 1),
                     "sd_real": round(sd_r, 3), "sd_p50": round(float(np.nanmedian(sd)), 3), "sd_p95": round(float(np.nanpercentile(sd, 95)), 3),
                     "sd_rank": round(float(np.nanmean(sd < sd_r)), 3),
                     "pfmin_real": round(pfmin_r, 3), "pfmin_p50": round(float(np.nanmedian(pfmin)), 3), "pfmin_p95": round(float(np.nanpercentile(pfmin, 95)), 3),
                     "pfmin_rank": round(float(np.nanmean(pfmin < pfmin_r)), 3), "draws": draws})
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(out_dir, "placebo_dd.csv"), index=False)
    print(f"\nПлацебо ml по Σ / DD и мин. PF ({draws} розыгрышей):")
    print(df.to_string(index=False))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--tf", default="2h")
    ap.add_argument("--years", default="2022-2025")
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--base", default="{}", help="JSON базового узла")
    ap.add_argument("--grid", default="{}", help="JSON сетки {ось: [значения]} — декартово произведение поверх базы")
    ap.add_argument("--nodes", default=None, help="JSON-файл со списком узлов (вместо base/grid)")
    ap.add_argument("--facts", action="store_true", help="ступень F: события без цепочки, одна нога")
    ap.add_argument("--placebo", type=int, default=0, help="число розыгрышей плацебо состояния (случайные флаги той же доли по годам)")
    ap.add_argument("--placebo-kind", default="state", choices=["state", "confirm", "ml", "exit", "reentry", "pat", "combo", "mfilt", "pfa", "sub", "ssr", "auto", "xsh", "mf2", "amr", "gpos"],
                    help="state — случайные флаги состояния (режима); confirm — случайные флаги паттерна подтверждения той же доли; "
                         "ml — случайное вето той же доли допущенных гейтом ML событий (по паре и году, блоки — сутки)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--data-dir", default=DATA_DIR)
    ap.add_argument("--out-dir", default=OUT_DIR)
    ap.add_argument("--pred-dir", default="", help="ось ml: каталог(и) дампа предсказаний через запятую")
    ap.add_argument("--placebo-dd", action="store_true",
                    help="плацебо ml: по каждому розыгрышу — maxDD IS по дневному P&L 2022–2025, Σ / DD и мин. PF года → out/<tag>/placebo_dd.csv")
    a = ap.parse_args()
    global PRED_DIRS, PLACEBO_DD
    PRED_DIRS = [p for p in a.pred_dir.split(",") if p]
    PLACEBO_DD = bool(a.placebo_dd)
    y0, y1 = a.years.split("-")
    years = list(range(int(y0), int(y1) + 1))
    pairs = a.pairs or PAIRS_ALL
    base = json.loads(a.base)
    nodes = make_nodes(base, json.loads(a.grid), a.nodes)
    out_dir = os.path.join(a.out_dir, a.tag)
    os.makedirs(out_dir, exist_ok=True)
    print(f"Grid-Range стенд: {len(nodes)} узлов × {len(pairs)} пар, {a.years}, {'ФАКТЫ' if a.facts else 'ДЕНЬГИ'}, slip {SLIP}, воркеров {a.workers}"
          + (f", дампы {PRED_DIRS}" if PRED_DIRS else ""))
    if PRED_DIRS:
        ensure_pf_events(nodes, a.tf, years, a.data_dir, a.out_dir, a.workers)
    if any(float(nd["pf_atr_q"]) > 0 for nd in nodes):          # часть 4: события порога ATR % портфеля (все 36 пар)
        ensure_pfa_events(nodes, a.tf, years, a.data_dir, a.out_dir, a.workers)
    args = [(p, a.tf, years, nodes, a.facts, a.data_dir, a.placebo, a.seed, a.placebo_kind)
            + (((PRED_DIRS, a.out_dir) + ((True,) if PLACEBO_DD else ())) if PRED_DIRS else ()) for p in pairs]
    t0 = time.time()
    dd_acc: Dict[int, np.ndarray] = {}

    k2e_acc: Dict[int, List[np.ndarray]] = {}

    def _take_dd(r: Dict) -> Dict:
        """--placebo-dd: дневной P&L розыгрышей суммируется по парам сразу (не держать 36 пар × узлы в памяти); блок M2 — так же часовые ряды K2′."""
        for k, v in (r.pop("placebo_dd", None) or {}).items():
            dd_acc[k] = v if k not in dd_acc else dd_acc[k] + v
        for k, v in (r.pop("placebo_k2e", None) or {}).items():
            k2e_acc[k] = list(v) if k not in k2e_acc else [a_ + b_ for a_, b_ in zip(k2e_acc[k], v)]
        return r
    if a.workers > 1:
        with Pool(a.workers) as pool:
            results = [_take_dd(r) for r in pool.imap(run_pair, args)]
    else:
        results = [_take_dd(run_pair(x)) for x in args]
    for r in results:
        if "error" in r:
            print("  ⛔", r["error"])
    if a.facts:
        parts = [f for r in results if "facts" in r for f in r["facts"]]
        df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
        df.to_feather(os.path.join(out_dir, "facts_events.feather"))
        rows = []
        for (k, y), g in df.groupby(["node", "year"]):
            rows.append({"node": k, "year": y, "N": len(g), "p_mean": round((g["res"] == "mean").mean(), 3), "p_stop": round((g["res"] == "stop").mean(), 3),
                         "p_time": round((g["res"] == "time").mean(), 3), "med_bars": float(g["bars"].median()),
                         "E_atr": round(float(g["gain"].mean()), 3), "E_mean": round(float(g.loc[g["res"] == "mean", "gain"].mean()), 3) if (g["res"] == "mean").any() else np.nan,
                         "E_stop": round(float(g.loc[g["res"] == "stop", "gain"].mean()), 3) if (g["res"] == "stop").any() else np.nan,
                         "dev_med": round(float(g["dev"].median()), 2), "stop_atr_med": round(float(g["stop_atr"].median()), 2),
                         "N_long": int((g["side"] == 1).sum()), "p_mean_long": round((g.loc[g["side"] == 1, "res"] == "mean").mean(), 3) if (g["side"] == 1).any() else np.nan,
                         "p_mean_short": round((g.loc[g["side"] == -1, "res"] == "mean").mean(), 3) if (g["side"] == -1).any() else np.nan})
        fs = pd.DataFrame(rows)
        fs.to_csv(os.path.join(out_dir, "facts.csv"), index=False)
        nodes_csv(nodes, out_dir)
        print(f"\n{'узел':>4} | {'отличие от базы':44s} | год  |     N | P(ср) | P(слом) | P(бар) | баров | E ATR  | E(ср) | E(слом) | dev | стоп ATR")
        for k, n in enumerate(nodes):
            diff = {kk: v for kk, v in n.items() if base.get(kk, gc.DEFAULTS.get(kk, EXEC_DEFAULTS.get(kk))) != v}
            desc = ", ".join(f"{kk}={v}" for kk, v in diff.items())[:44] or "база"
            for _, r in fs[fs["node"] == k].iterrows():
                print(f"{k:>4} | {desc:44s} | {int(r['year'])} | {int(r['N']):5d} | {r['p_mean']:.3f} | {r['p_stop']:.3f}   | {r['p_time']:.3f}  | {r['med_bars']:5.1f} | "
                      f"{r['E_atr']:+.3f} | {r['E_mean']:+.2f} | {r['E_stop']:+.2f}   | {r['dev_med']:.2f} | {r['stop_atr_med']:.2f}")
    else:
        parts = [r["trades"] for r in results if isinstance(r.get("trades"), pd.DataFrame) and not r["trades"].empty]
        trades = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
        if trades.empty:
            print("сделок нет")
            return
        trades.to_feather(os.path.join(out_dir, "trades.feather"))
        summarize(trades, nodes, years, out_dir)
        print_summary(out_dir, nodes, years, base)
        if a.placebo > 0 and a.placebo_kind in ("exit", "reentry"):      # m5: плацебо случайных выходов / перезаходов — только Σ / DD и мин. PF
            if dd_acc:
                ml_placebo_dd_summary(results, dd_acc, trades, nodes, years, a.placebo, out_dir)
        elif a.placebo > 0 and a.placebo_kind == "ml":
            ml_placebo_summary(results, trades, nodes, years, a.placebo, out_dir)
            if dd_acc:
                ml_placebo_dd_summary(results, dd_acc, trades, nodes, years, a.placebo, out_dir)
            if k2e_acc:
                k2e_summary(k2e_acc, a.placebo, out_dir)
        elif a.placebo > 0:
            pl = pd.DataFrame([r for res in results if "placebo" in res for r in res["placebo"]])
            if not pl.empty:
                pl.to_feather(os.path.join(out_dir, "placebo.feather"))
                print(f"\nПлацебо состояния ({a.placebo} розыгрышей): перцентиль Σ узла среди случайных флагов той же доли, по годам и за всё окно")
                for k in range(len(nodes)):
                    t = trades[trades["node"] == k]
                    pk = pl[pl["node"] == k]
                    if t.empty or pk.empty:
                        continue
                    cells = []
                    for y in years + ["all"]:
                        real = t["pnl"].sum() if y == "all" else t.loc[t["year"] == y, "pnl"].sum()
                        draws = pk.groupby("draw")["pnl"].sum() if y == "all" else pk[pk["year"] == y].groupby("draw")["pnl"].sum()
                        draws = draws.reindex(range(a.placebo), fill_value=0.0)
                        cells.append(f"{y}: {real:.0f} vs p50 {draws.quantile(0.5):.0f} / p95 {draws.quantile(0.95):.0f} → перц {100 * (draws < real).mean():.0f}")
                    print(f"  узел {k}: " + " | ".join(cells))
    print(f"\nготово за {time.time() - t0:.0f} с → {out_dir}")


if __name__ == "__main__":
    main()
