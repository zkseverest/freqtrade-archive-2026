# План исследования таргета `extrema` (FreqAI multipair, 1h)

## Context

Закончено исследование PPR (май-2026, лучшая `v17_re_h24_t60`: +81.94%, Sharpe 7.74). Следующий
таргет — **`extrema_smoothed`** (T05): регрессионный score ∈ [−1,+1], предсказывает близость к
локальному экстремуму (min/max через `argrelextrema` + gaussian smoothing). Принципиальное отличие
от PPR — **нет структурного свечного паттерна-маски** (`mask: always_on`): фильтр входа — сам
ML-score (score < −thr → long у минимума, > +thr → short у максимума). Из PPR известно, что
ML-only без структурного фильтра давал −90% DD — поэтому в план жёстко заложены контрольный
ML-only baseline, lookahead-аудит и Target Lab-валидация ДО обучения.

Параллельно VPS-2 расширяется с 6 до **24 vCPU при RAM 15Gi** (без роста RAM). В прошлый раз доп.
ядра не утилизировались — этот план фиксирует конкретные параметры параллелизма с учётом того, что
**узкое место — RAM и диск, а не CPU**.

Дополнительно: в Feature Lab появились новые группы фич, включая **объём спотовой пары**
(`vol_spot_*`, `perp_spot_*` в `features/volume.py`) — включаем их в исследование extrema.

---

## Раздел A — Параметры VPS-2: как реально занять 24 ядра при RAM 15Gi

**Замер текущего состояния (read-only, 2026-05-26):**
- CPU: 6 vCPU AMD EPYC 7763 (1 thread/core) → апгрейд до 24
- RAM: 15Gi, **swap = 0** ← жёсткий потолок параллелизма
- Диск: 96G total, **84G занято (88%), свободно 13G** ← риск #1 уже активен
- `models/` = 12G (накопленный TensorBoard), `data/` = 497M, `backtest_results/` = 9.6M

**Почему ядра не использовались раньше:** основное время Feature Lab — однопоточная сборка фич +
MI; permutation параллелится только по ~20-40 фичам. FreqAI обучает 1 XGBoost-модель на пару/окно
(~1440 строк × ~28 фич) — это не масштабируется за ~8 потоков. Итог: при последовательном прогоне
пар бо́льшая часть ядер простаивает. **Правильный рычаг — параллелизм ПО ПАРАМ (процессы), а не
внутри одной модели.**

### A.1 Feature Lab (батч по парам) — RAM-bound, целевая раскладка `6 воркеров × 4 потока = 24`

При 15Gi каждый воркер грузит df пары + строит до ~226 raw-фич (пик ~1.5–2Gi). Безопасно **≤ 6
воркеров** (≈ 9–12Gi пик, остаётся запас). Запуск в `tmux`:

```bash
FL_N_JOBS=4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  python3 batch_run_fl_extrema.py --workers 6 --threads-per-worker 4
```

- `--workers 6` → ProcessPoolExecutor: 6 пар одновременно (RAM-лимит).
- `FL_N_JOBS=4` → внутри воркера permutation/XGBoost.fit на 4 потока (6×4 = 24, без oversubscription).
- `OMP_NUM_THREADS=1` / `OPENBLAS_NUM_THREADS=1` → гасим внутренние BLAS/OMP-потоки XGBoost во время
  `permutation_importance` (иначе 6×4×N = fork-bomb). `selection.py:155` уже делает
  `model.set_params(n_jobs=1)` перед permutation — env-переменные закрывают остаток.
- **Действие по коду:** `batch_run_fl_extrema.py` сейчас прогоняет пары последовательно. Перед
  запуском **добавить `--workers` / `--threads-per-worker`** по образцу
  `batch_run_fl_multipair_ppr.py` (ProcessPoolExecutor, env FL_N_JOBS/OMP_NUM_THREADS на воркер).
  Это и есть фикс «ядра простаивают».
- Мониторинг RAM: `watch -n5 free -h` в соседней tmux-панели; при `available < 2Gi` — снизить до
  `--workers 4 --threads-per-worker 6`.

### A.2 FreqAI backtest/train — `num_threads` + параллель по конфигам в tmux

XGBoost на малых данных не масштабируется за ~8-12 потоков. Поэтому:
- В config FreqAI `model_training_parameters`: `"num_threads": 12` (не 24 — диминишинг; не 6).
- Чтобы занять 24 ядра — запускать **2 backtest-прогона одновременно** (разные конфиги/стратегии)
  в отдельных tmux-окнах, каждый `num_threads=12`. RAM: один freqai-backtest ~3–5Gi → 2 конкурентных
  ≈ 6–10Gi, влезает в 15Gi. **3 параллельных — НЕ запускать** (OOM-риск без swap).
- Перед запуском в config убрать любые `"n_jobs": -1` (грабли oversubscription из риска #4).

### A.3 Диск (блокирующее условие старта)

Диск 88% — риск переполнения уже реален. **Phase −1 обязательна до любых прогонов:**
1. Заархивировать старые `models/<id>/` в S3: `tar czf - models/<old> | rclone rcat --s3-no-check-bucket beget:1659b4b9af66/backups/vps2/models/<old>.tar.gz` (НЕ удалять TB без согласования — риск #3).
2. После подтверждения выгрузки — `rm -rf models/<old>/`, оставить только актуальную модель.
3. FreqAI backtest **без HTML** (`--export trades` только; HTML-отчёт ~1Gi/стратегия — риск #1).
4. Цель: довести `Use%` до ≤ 60% перед стартом. `df -h /` после каждой фазы.

---

## Раздел B — Фазы исследования extrema

Файлы-основа: таргет `analytics/target_lab/targets/extrema_smoothed.py`
(`compute(df, order, time_stop_h)` + `reference_feature` = swing_position, past-only); oracle
`analytics/target_lab/core/oracle_extrema.py`; конфиг `analytics/feature_lab/configs/extrema_btc_1h.yaml`;
маска `analytics/signals/always_on.py`.

### Phase 0 — Target Lab: подтвердить предсказуемость (1–2 ч)
- Запуск `analytics/target_lab/batch_run_extrema.py` — 36 пар × 6 вариантов (order∈{8,12,16}, time_stop∈{24,36,48}).
- Пороги MODEL_LAB (extrema): Oracle Sharpe > 2.5, IC > 0.04, Stability σ < 1.0, TP hit-rate > 0.40.
- **Lookahead sanity-check (СТОП-условие):** IC > 0.20 или Oracle Sharpe > 8 → утечка, пересчитать
  формулу. `reference_feature` корр. с `compute()` > 0.5 → СТОП.
- Артефакт: выбранные `order` / `time_stop_h` + список MODEL_LAB-пар (известно: T05 = 13/36).

### Phase 1 — Feature Lab multipair: какие группы предсказывают extrema (2–3 ч)
- `batch_run_fl_extrema.py` на ~31 паре, `mask: always_on`, `use_reduced: false` (raw — PCA размазывает, риск #12).
- **order в таргете = order из Phase 0** (рассинхрон = модель учит не тот таргет, риск #19).
- Группы фич (включая новые): `swing_position` (= reference_feature, ожидаемо топ), `momentum`,
  `trend`, `volatility`, `volume` (**+ spot-volume, см. Раздел C**), `regime`, `returns`,
  `multi_timeframe` (HTF через `resample().shift(1)` — риск #13), `microstructure`, `time_features`,
  `macd_extended`, `sequence_patterns`, `ichimoku`.
- Отбор: `corr 0.90`, `mi_top_n 40`, `perm 5×3`, `final_top_n 20`, VIF<10.
- FI-аномалии (СТОП): одна фича perm > 0.10 при baseline 0.005–0.02; HTF-фича MI>0.40 при perm<0.001
  (скрытый lookahead); top-1 > 3× top-2.
- Артефакт: STABLE-наборы `ex_rc` (компактный), `ex_re` (расширенный), `ex_ga` (групповые агрегаты).
  Отбор ТОЛЬКО на multipair-агрегатах (≥30 пар), не по одной паре (риск #11, #15).

### Phase 2 — Матрица стратегий + обязательный ML-only контроль (3–4 ч на 24 vCPU)
- Матрица: 3 feature-set × пороги входа {0.3, 0.5, 0.7}. Имена `ex_v1_<fset>_thr<XX>`.
- Архитектура стратегии (отличие от PPR):
  - `set_freqai_targets`: `&-extrema = extrema_smoothed.compute(df, order=N)` на ВСЕХ барах
    (никакого `.where(mask)` — риск #16/ошибка #24).
  - `populate_entry_trend`: long где `&-extrema < -thr`, short где `> +thr`.
  - Exit: TP = entry ± ATR_MULT×ATR + `time_stop_h`, **без структурного SL-барьера** (mean-reversion).
- **Контроль (критично, риск #17):** одна стратегия — чистый ML-only порог; одна — гибрид
  (порог + доп. фильтр vol_regime / дистанция swing). Сравнить DD: ожидаем ML-only хуже.
- Запуск: 2 backtest параллельно в tmux (Раздел A.2), `--export trades`, без HTML.

### Phase 3 — Sweeps: order / train_period / time_stop (2–3 ч)
- order ∈ {8,16,24,32} (аналог horizon); train_period ∈ {30,60,90,180,365} (ожидаем sweet spot ~60
  как в PPR — гипотеза); time_stop ∈ {12,24,36,48}h.

### Phase 4 — Per-pair + Feature Importance (1–2 ч)
- `analyze_pairs_v15_v16.py` — топ-устойчивые пары; сравнить с PPR-топ10 (1000SHIB, SUSHI, XMR, BAND).
- `analyze_fi_v15.py --prefix ex_` — медианная FI по всем стратегиям/окнам (не одно окно).
- Кросс-таргетный вывод: swing_position топ? regime/volatility как в PPR? extrema vs PPR на одних парах/Q1-2026.

---

## Раздел C — Интеграция фич объёма спотовой пары

Новое в `analytics/feature_lab/features/volume.py:56–99` — подмешивание объёма СПОТ-пары к перпу:
- Механизм: `cli.py:66–84` — деривация `BTC/USDT:USDT → BTC/USDT`, load_feather из
  `spot_userdata_dir`, выравнивание `reindex()` по индексу перпа (оба 1h).
- Фичи: `vol_spot_zscore_48/100`, `vol_spot_ratio_20/50`, `perp_spot_vol_ratio`,
  `perp_spot_ratio_zscore_48/100` (детектор «шорты без покупки спота»), `obv_spot_change_10`.
- Известный IC: `vol_spot_zscore` 0.11–0.29 (волатильность); ratio-фичи слабее по направлению.

**Действия:**
1. В конфиг extrema (Phase 1) добавить `spot_userdata_dir: /home/dev/trade/user_data` и группу `volume`.
2. **Проверить наличие спотовых данных** на VPS-2: `data/binance/BTC/USDT-1h.feather` (НЕ futures).
   Если нет — `download_data` для спот-пар по списку 31 пары до запуска FL (иначе spot-фичи = NaN,
   `max_nan_ratio` их выкинет). Шаблон: `analytics/feature_lab/configs/volume_spot_test_btc.yaml`
   (`max_nan_ratio: 0.35` — допуск на разреженный спот).
3. Отследить в FI: переживают ли `vol_spot_*` отбор для extrema (отдельная строка в отчёте Phase 4).

---

## Раздел D — Риски (ключевые)

Технические: диск 100% (#1 — активен сейчас), TB logdir = `/models` не подпапка (#2), не удалять TB
без согласования (#3), oversubscription `n_jobs` (#4, см. Раздел A), backtest = `.zip` не `.json`
(#6, `identifier` из `_config.json` внутри zip), SSH disconnect → tmux (#7), rclone
`--s3-no-check-bucket` (#8), покрытие данных пар (#10).
Методологические: один BTC нерепрезентативен (#11), PCA размазывает (#12),
**lookahead в HTF/reference — стоил недели** (#13, всё через `resample().shift(1)`), не делать
выводов по одной паре (#15), FI-стабильность ≠ перенос между наборами пар (#16).
Специфичные для extrema: ML-only baseline обязателен (#17), exit без SL (#18), order в
`set_freqai_targets` = Target Lab (#19).

---

## Files to create / modify

- **Модифицировать** `analytics/batch_run_fl_extrema.py` ← добавить `--workers` /
  `--threads-per-worker` + env FL_N_JOBS/OMP_NUM_THREADS на воркер (по образцу
  `batch_run_fl_multipair_ppr.py`) — иначе 24 ядра не утилизируются.
- **Дополнить** `analytics/feature_lab/configs/extrema_btc_1h.yaml` (и multipair-конфиг) ←
  `spot_userdata_dir` + группа `volume`.
- Стратегия Phase 2 в `user-data-ai/strategies/` + журнал `<StrategyName>.md`.
- FreqAI config: `num_threads: 12`, убрать `n_jobs: -1`, `--export trades` без HTML.

## Verification

1. **Параллелизм утилизируется:** во время FL-батча в соседней tmux-панели `htop` показывает ~20–24
   занятых ядра; `free -h` → `available` не падает < 2Gi.
2. **Диск под контролем:** `df -h /` после каждой фазы ≤ 60%; модели выгружены в S3 до удаления.
3. **Нет lookahead:** Phase 0 IC < 0.20 и Oracle Sharpe < 8; Phase 1 нет фичи с perm>0.10 при
   baseline 0.005–0.02; HTF-фичи не дают MI>0.40 при perm≈0.
4. **ML-only контроль:** в Phase 2 сравнение DD ML-only vs гибрид зафиксировано в отчёте.
5. **Spot-volume:** в FI Phase 4 явно отмечено, переживают ли `vol_spot_*` отбор.
6. Финальный отчёт → после подтверждения `lightrag_save` в `notes/`.

> Перед каждым тяжёлым прогоном — спросить: локально или VPS-2 (правило памяти).
