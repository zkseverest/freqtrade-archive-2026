# Feature Lab: mp_20260523_122830_1INCH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **198**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_50` | 0.02556 | 0.0321 |
| 2 | `sequence_patterns__ll_count_10` | 0.00818 | 0.0130 |
| 3 | `swing_position__swing_pos_240` | 0.00652 | 0.0172 |
| 4 | `momentum__cci_28` | 0.00577 | 0.0203 |
| 5 | `multi_timeframe__1d_ema_dist_20` | 0.00517 | 0.2119 |
| 6 | `time__hours_to_friday_8utc` | 0.00434 | 0.0108 |
| 7 | `time__dom_sin` | 0.00382 | 0.0231 |
| 8 | `multi_timeframe__1d_trend` | 0.00361 | 0.2154 |
| 9 | `sequence_patterns__trend_structure_10` | 0.00354 | 0.0153 |
| 10 | `multi_timeframe__4h_rsi_14` | 0.00329 | 0.4099 |
| 11 | `momentum__cci_21` | 0.00325 | 0.0158 |
| 12 | `regime__ret_skew_50` | 0.00286 | 0.0322 |
| 13 | `time__hour_cos` | 0.00238 | 0.0150 |
| 14 | `regime__ret_kurt_50` | 0.00135 | 0.0400 |
| 15 | `sequence_patterns__ll_count_5` | 0.00083 | 0.0202 |
| 16 | `volatility__bb_width_50` | 0.00081 | 0.0174 |
| 17 | `regime__trend_strength_100` | 0.00068 | 0.0348 |
| 18 | `volatility__realized_vol_10` | 0.00021 | 0.0215 |
| 19 | `microstructure__gap_open` | 0.00004 | 0.0128 |
| 20 | `time__is_asia` | 0.00002 | 0.0126 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 9.58 ⚠️ |
| `sequence_patterns__ll_count_10` | 6.76 ⚠️ |
| `sequence_patterns__trend_structure_10` | 6.21 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 5.14 ⚠️ |
| `regime__trend_strength_100` | 4.98 ✅ |
| `multi_timeframe__1d_trend` | 3.86 ✅ |
| `momentum__cci_28` | 3.72 ✅ |
| `momentum__cci_21` | 3.47 ✅ |
| `swing_position__swing_pos_240` | 3.06 ✅ |
| `sequence_patterns__ll_count_5` | 2.12 ✅ |
| `volatility__bb_width_50` | 2.08 ✅ |
| `volatility__realized_vol_10` | 1.63 ✅ |
| `time__hour_cos` | 1.37 ✅ |
| `time__is_asia` | 1.36 ✅ |
| `microstructure__cvd_change_50` | 1.34 ✅ |
| `regime__ret_kurt_50` | 1.30 ✅ |
| `regime__ret_skew_50` | 1.26 ✅ |
| `time__dom_sin` | 1.10 ✅ |
| `time__hours_to_friday_8utc` | 1.07 ✅ |
| `microstructure__gap_open` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02556, top_mi=0.4099, max_vif=9.58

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

![joint_microstructure_cvd_change_50](plots/joint_microstructure_cvd_change_50.png)

![joint_sequence_patterns_ll_count_10](plots/joint_sequence_patterns_ll_count_10.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)
