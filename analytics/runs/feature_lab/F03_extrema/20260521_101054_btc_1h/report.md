# Feature Lab: extrema_btc_1h

**Target:** `extrema_smoothed` {'order': 16, 'time_stop_h': 36}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **138**
- After quality filter: **137**
- After correlation prune: **93**
- After MI top-N: **40**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__dmn_14` | 0.02473 | 0.1309 |
| 2 | `momentum__roc_20` | 0.01819 | 0.1467 |
| 3 | `volume__mfi_14` | 0.01809 | 0.1725 |
| 4 | `swing_position__dist_to_high_24` | 0.01396 | 0.1215 |
| 5 | `time__hour_sin` | 0.01348 | 0.0480 |
| 6 | `momentum__roc_10` | 0.01222 | 0.1473 |
| 7 | `swing_position__swing_pos_8` | 0.01172 | 0.0474 |
| 8 | `volume__eom_14` | 0.01157 | 0.1684 |
| 9 | `volume__mfi_28` | 0.00894 | 0.0793 |
| 10 | `returns__cum_ret_50` | 0.00655 | 0.0532 |
| 11 | `swing_position__dist_to_low_12` | 0.00575 | 0.0853 |
| 12 | `swing_position__dist_to_high_8` | 0.00568 | 0.0625 |
| 13 | `swing_position__dist_to_low_24` | 0.00488 | 0.1442 |
| 14 | `trend__supertrend_dir` | 0.00412 | 0.0872 |
| 15 | `volume__cmf_50` | 0.00289 | 0.0456 |
| 16 | `volume__vol_zscore_50` | 0.00277 | 0.0513 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_8` | 6.96 ⚠️ |
| `swing_position__dist_to_high_8` | 5.64 ⚠️ |
| `swing_position__dist_to_low_12` | 5.56 ⚠️ |
| `trend__dmn_14` | 4.98 ✅ |
| `momentum__roc_20` | 4.50 ✅ |
| `momentum__roc_10` | 4.26 ✅ |
| `volume__eom_14` | 4.02 ✅ |
| `volume__mfi_14` | 3.91 ✅ |
| `volume__mfi_28` | 3.39 ✅ |
| `swing_position__dist_to_low_24` | 3.06 ✅ |
| `returns__cum_ret_50` | 2.79 ✅ |
| `swing_position__dist_to_high_24` | 2.61 ✅ |
| `trend__supertrend_dir` | 2.15 ✅ |
| `volume__cmf_50` | 1.98 ✅ |
| `volume__vol_zscore_50` | 1.33 ✅ |
| `time__hour_sin` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.02473, top_mi=0.1725, max_vif=6.96

**Next steps:**
- Передать selected_features.yaml в Model Lab
- Зафиксировать список фич и таргет в FreqAI стратегии
- Запустить walk-forward валидацию

## Agent Notes

**Воронка sanity:** 138 → 137 → 93 → 40 → 16 — нормальная воронка, потери ожидаемые.

**Группы выжили:**
- swing_position: 4/12 — dist_to_high/low оказались сильнее чем swing_pos. dist_to_high_24 (#4 perm) — ключевая. ATR-нормированная дистанция информативнее чем [0,1] позиция.
- volume: 5/16 — доминирует. mfi_14 (#3), eom_14 (#8), mfi_28 (#9), cmf_50 (#15), vol_zscore_50 (#16). Объём у BTC разворотов очень информативен.
- trend: 2/16 — dmn_14 (#1 по perm, 0.02473!) и supertrend_dir (#14). DI- растёт перед локальным минимумом.
- momentum: 2/16 — roc_10 и roc_20. RSI/CCI/WilliamsR не выжили — ROC чище передаёт импульс.
- returns: 1/16 — cum_ret_50. Долгосрочный накопленный ретурн как контекст перерастяженности.
- time_features: 1/16 — hour_sin. BTC свинги на 1h имеют выраженную дневную периодичность.
- regime: 0 — вытеснены более прямыми сигналами.
- microstructure: 0 — структура тела/хвостов не добавляет сигнала поверх swing_position.
- volatility: 0 — BB %B и ATR вытеснены swing_position (более прямая нормировка).

**Топ-1 неожиданность:** trend__dmn_14 (#1). DMI-minus — сила нисходящего движения. У локального минимума DI- на пике, у максимума — близок к нулю. Ключевой сигнал для extrema.

**VIF:** max=6.96 на swing_pos_8 — коллинеарна с dist_* (одна позиция, разные нормировки). VIF < 10 → проходит.

**MI vs Perm:** mfi_14 топ по MI (0.1725) но #3 по perm — XGBoost даёт другой рейтинг чем линейный MI. ROC лидирует по perm (0.0182).

## Visualizations

### Funnel
![Funnel](plots/01_funnel.png)

### Group survival
![Group survival](plots/02_group_survival.png)

### Correlation before pruning
![Correlation before pruning](plots/03_corr_before.png)

### Correlation after pruning
![Correlation after pruning](plots/04_corr_after.png)

### Cluster map (multicollinearity)
![Cluster map (multicollinearity)](plots/05_clustermap.png)

### PCA projection
![PCA projection](plots/06_pca.png)

### Mutual Information top-30
![Mutual Information top-30](plots/07_mi_top.png)

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### MI vs Permutation
![MI vs Permutation](plots/09_mi_vs_perm.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_momentum_roc_20](plots/joint_momentum_roc_20.png)

![joint_trend_dmn_14](plots/joint_trend_dmn_14.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
