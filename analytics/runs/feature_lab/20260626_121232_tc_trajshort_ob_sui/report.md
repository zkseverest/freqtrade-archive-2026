# Feature Lab: tc_trajshort_ob_sui

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **310**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_20` | 0.02436 | 0.0593 |
| 2 | `volume__cmf_50` | 0.01715 | 0.0440 |
| 3 | `multi_timeframe__4h_rsi_14` | 0.01168 | 0.0614 |
| 4 | `microstructure__true_range_rel` | 0.00950 | 0.0664 |
| 5 | `returns__logret_lag_13` | 0.00923 | 0.0573 |
| 6 | `strategy_metrics__tail_ratio_168` | 0.00517 | 0.0466 |
| 7 | `ichimoku__senkou_a_vs_b` | 0.00482 | 0.1045 |
| 8 | `trend__adx_14` | 0.00390 | 0.0470 |
| 9 | `sequence_patterns__dir_signature_8` | 0.00363 | 0.0812 |
| 10 | `returns__ret_lag_1` | 0.00353 | 0.0450 |
| 11 | `levels__dist_pdh` | 0.00294 | 0.0520 |
| 12 | `multi_timeframe__1d_trend` | 0.00288 | 0.0418 |
| 13 | `ichimoku__tk_spread` | 0.00257 | 0.0504 |
| 14 | `returns__ret_lag_5` | 0.00242 | 0.0468 |
| 15 | `macd_extended__macd_zscore_50` | 0.00140 | 0.0552 |
| 16 | `impulse__range_velocity` | 0.00121 | 0.0660 |
| 17 | `prediction_proxy__ppx_flip_rate_96` | 0.00097 | 0.0416 |
| 18 | `smart_money__fvg_bull_count_50` | 0.00047 | 0.0679 |
| 19 | `time__dow_sin` | 0.00001 | 0.0440 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_change_20` | 2.19 ✅ |
| `macd_extended__macd_zscore_50` | 1.69 ✅ |
| `ichimoku__tk_spread` | 1.59 ✅ |
| `levels__dist_pdh` | 1.54 ✅ |
| `multi_timeframe__4h_rsi_14` | 1.25 ✅ |
| `volume__cmf_50` | 1.13 ✅ |
| `sequence_patterns__dir_signature_8` | 1.11 ✅ |
| `returns__logret_lag_13` | 1.06 ✅ |
| `smart_money__fvg_bull_count_50` | 1.06 ✅ |
| `returns__ret_lag_5` | 1.05 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.03 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.01 ✅ |
| `trend__adx_14` | 1.01 ✅ |
| `microstructure__true_range_rel` | 1.00 ✅ |
| `returns__ret_lag_1` | 1.00 ✅ |
| `multi_timeframe__1d_trend` | 1.00 ✅ |
| `time__dow_sin` | 1.00 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.00 ✅ |
| `impulse__range_velocity` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02436, top_mi=0.1045, max_vif=2.19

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

![joint_microstructure_cvd_change_20](plots/joint_microstructure_cvd_change_20.png)

![joint_multi_timeframe_4h_rsi_14](plots/joint_multi_timeframe_4h_rsi_14.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)
