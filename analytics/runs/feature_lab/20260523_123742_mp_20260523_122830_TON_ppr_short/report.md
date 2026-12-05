# Feature Lab: mp_20260523_122830_TON_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__true_range_rel` | 0.01376 | 0.0733 |
| 2 | `multi_timeframe__1d_trend` | 0.00941 | 0.0383 |
| 3 | `volume__eom_14` | 0.00776 | 0.0509 |
| 4 | `regime__ret_skew_50` | 0.00771 | 0.0327 |
| 5 | `returns__ret_lag_2` | 0.00734 | 0.0250 |
| 6 | `returns__cum_ret_5` | 0.00666 | 0.0211 |
| 7 | `volatility__atr_7` | 0.00577 | 0.0232 |
| 8 | `time__is_europe` | 0.00566 | 0.0260 |
| 9 | `swing_position__dist_to_low_48` | 0.00473 | 0.0293 |
| 10 | `swing_position__dist_to_high_120` | 0.00444 | 0.0540 |
| 11 | `swing_position__dist_to_low_24` | 0.00385 | 0.0406 |
| 12 | `time__is_us` | 0.00347 | 0.0724 |
| 13 | `swing_position__dist_to_high_48` | 0.00307 | 0.0197 |
| 14 | `swing_position__dist_to_high_12` | 0.00295 | 0.0334 |
| 15 | `time__hour_sin` | 0.00246 | 0.0720 |
| 16 | `multi_timeframe__4h_adx` | 0.00226 | 0.0726 |
| 17 | `trend__dmn_14` | 0.00144 | 0.0876 |
| 18 | `returns__cum_ret_3` | 0.00132 | 0.0890 |
| 19 | `microstructure__gap_filled` | 0.00107 | 0.0194 |
| 20 | `time__is_asia` | 0.00049 | 0.0379 |
| 21 | `sequence_patterns__is_wr4` | 0.00030 | 0.0217 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `time__hour_sin` | 7.20 ⚠️ |
| `returns__cum_ret_3` | 6.92 ⚠️ |
| `microstructure__true_range_rel` | 5.74 ⚠️ |
| `returns__ret_lag_2` | 4.80 ✅ |
| `time__is_asia` | 3.65 ✅ |
| `time__is_us` | 3.49 ✅ |
| `trend__dmn_14` | 3.47 ✅ |
| `volatility__atr_7` | 3.12 ✅ |
| `time__is_europe` | 2.54 ✅ |
| `swing_position__dist_to_low_24` | 2.50 ✅ |
| `swing_position__dist_to_high_120` | 2.17 ✅ |
| `swing_position__dist_to_high_12` | 2.09 ✅ |
| `returns__cum_ret_5` | 2.05 ✅ |
| `swing_position__dist_to_high_48` | 2.02 ✅ |
| `volume__eom_14` | 1.98 ✅ |
| `swing_position__dist_to_low_48` | 1.88 ✅ |
| `multi_timeframe__4h_adx` | 1.75 ✅ |
| `regime__ret_skew_50` | 1.52 ✅ |
| `sequence_patterns__is_wr4` | 1.46 ✅ |
| `multi_timeframe__1d_trend` | 1.23 ✅ |
| `microstructure__gap_filled` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01376, top_mi=0.0890, max_vif=7.20

**Next steps:**
- Передать selected_features.yaml в Model Lab
- Зафиксировать список фич и таргет в FreqAI стратегии
- Запустить walk-forward валидацию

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

![joint_microstructure_true_range_rel](plots/joint_microstructure_true_range_rel.png)

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_volume_eom_14](plots/joint_volume_eom_14.png)
