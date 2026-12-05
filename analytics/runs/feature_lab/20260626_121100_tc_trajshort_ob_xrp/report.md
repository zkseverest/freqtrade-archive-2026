# Feature Lab: tc_trajshort_ob_xrp

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **312**
- After MI top-N: **50**
- After permutation importance: **11**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_low_120` | 0.03021 | 0.0575 |
| 2 | `sequence_patterns__range_expansion_10_50` | 0.02984 | 0.0842 |
| 3 | `strategy_metrics__cur_dd_168` | 0.01049 | 0.0846 |
| 4 | `time__hours_to_friday_8utc` | 0.00722 | 0.0928 |
| 5 | `macd_extended__price_macd_corr_10` | 0.00656 | 0.0531 |
| 6 | `impulse__accel_3` | 0.00520 | 0.0637 |
| 7 | `strategy_metrics__calmar_24` | 0.00398 | 0.0625 |
| 8 | `impulse__rv_ratio_5_20` | 0.00174 | 0.0501 |
| 9 | `returns__autocorr_1_50` | 0.00134 | 0.0881 |
| 10 | `momentum__rsi_7` | 0.00092 | 0.0537 |
| 11 | `smart_money__fvg_bear_count_10` | 0.00032 | 0.0490 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__calmar_24` | 1.90 ✅ |
| `momentum__rsi_7` | 1.87 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.46 ✅ |
| `smart_money__fvg_bear_count_10` | 1.44 ✅ |
| `swing_position__dist_to_low_120` | 1.37 ✅ |
| `strategy_metrics__cur_dd_168` | 1.20 ✅ |
| `impulse__accel_3` | 1.17 ✅ |
| `impulse__rv_ratio_5_20` | 1.12 ✅ |
| `macd_extended__price_macd_corr_10` | 1.07 ✅ |
| `returns__autocorr_1_50` | 1.07 ✅ |
| `time__hours_to_friday_8utc` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=11, top_perm=0.03021, top_mi=0.0928, max_vif=1.90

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

![joint_sequence_patterns_range_expansion_10_50](plots/joint_sequence_patterns_range_expansion_10_50.png)

![joint_strategy_metrics_cur_dd_168](plots/joint_strategy_metrics_cur_dd_168.png)

![joint_swing_position_dist_to_low_120](plots/joint_swing_position_dist_to_low_120.png)
