# Feature Lab: tc_atrratio_ob_xmr

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **312**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns__range_expansion_10_50` | 0.02308 | 0.1534 |
| 2 | `volatility__realized_vol_10` | 0.01919 | 0.0926 |
| 3 | `time__hours_to_friday_8utc` | 0.01650 | 0.0563 |
| 4 | `momentum__cci_28` | 0.01598 | 0.0662 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01367 | 0.0998 |
| 6 | `regime__hurst_50` | 0.01170 | 0.0588 |
| 7 | `impulse__atr_pct_5` | 0.00926 | 0.0975 |
| 8 | `strategy_metrics__kelly_72` | 0.00701 | 0.0536 |
| 9 | `swing_position__swing_pos_120` | 0.00518 | 0.0529 |
| 10 | `regime__ret_skew_50` | 0.00357 | 0.0890 |
| 11 | `levels__dist_pml` | 0.00347 | 0.1204 |
| 12 | `smart_money__fvg_bull_count_50` | 0.00332 | 0.0957 |
| 13 | `swing_position__dist_to_low_240` | 0.00328 | 0.1052 |
| 14 | `smart_money__ob_bull_age` | 0.00307 | 0.0593 |
| 15 | `levels__dist_pwl` | 0.00283 | 0.0906 |
| 16 | `momentum__roc_10` | 0.00213 | 0.0564 |
| 17 | `strategy_metrics__vov_24` | 0.00122 | 0.0723 |
| 18 | `strategy_metrics__max_dd_24` | 0.00106 | 0.1153 |
| 19 | `levels__dist_pdh` | 0.00091 | 0.0820 |
| 20 | `strategy_metrics__vov_168` | 0.00090 | 0.0541 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_low_240` | 5.47 ⚠️ |
| `levels__dist_pwl` | 4.53 ✅ |
| `swing_position__swing_pos_120` | 4.44 ✅ |
| `impulse__atr_pct_5` | 3.29 ✅ |
| `volatility__realized_vol_10` | 3.12 ✅ |
| `strategy_metrics__kelly_72` | 3.12 ✅ |
| `levels__dist_pdh` | 3.03 ✅ |
| `strategy_metrics__max_dd_24` | 2.83 ✅ |
| `momentum__cci_28` | 2.03 ✅ |
| `strategy_metrics__vov_24` | 1.94 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.87 ✅ |
| `momentum__roc_10` | 1.72 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.57 ✅ |
| `levels__dist_pml` | 1.52 ✅ |
| `strategy_metrics__vov_168` | 1.42 ✅ |
| `smart_money__fvg_bull_count_50` | 1.34 ✅ |
| `regime__hurst_50` | 1.33 ✅ |
| `regime__ret_skew_50` | 1.20 ✅ |
| `smart_money__ob_bull_age` | 1.18 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02308, top_mi=0.1534, max_vif=5.47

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

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
