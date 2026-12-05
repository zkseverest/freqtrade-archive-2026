# Feature Lab: tc_atrratio_ib_xmr

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **302**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_pwh` | 0.25247 | 0.0577 |
| 2 | `volatility__atr_ratio_200` | 0.15277 | 0.1165 |
| 3 | `smart_money__eql_count_20` | 0.07157 | 0.0442 |
| 4 | `impulse__atr_pct_5` | 0.06932 | 0.0889 |
| 5 | `strategy_metrics__ret_skew_24` | 0.03091 | 0.0929 |
| 6 | `impulse__range_expansion` | 0.02664 | 0.0800 |
| 7 | `levels__dist_roll120l` | 0.02651 | 0.0569 |
| 8 | `macd_extended__hist_energy_20` | 0.02488 | 0.0523 |
| 9 | `volatility__bb_width_20` | 0.01938 | 0.0409 |
| 10 | `prediction_proxy__ppx_flip_rate_48` | 0.01697 | 0.0430 |
| 11 | `regime__ret_kurt_50` | 0.01374 | 0.0702 |
| 12 | `smart_money__eql_dist_50` | 0.01191 | 0.0482 |
| 13 | `returns__autocorr_1_50` | 0.01115 | 0.0519 |
| 14 | `time__dow_cos` | 0.00686 | 0.0435 |
| 15 | `microstructure__true_range_rel` | 0.00662 | 0.0712 |
| 16 | `sequence_patterns__range_expansion_10_50` | 0.00652 | 0.0746 |
| 17 | `momentum__cci_14` | 0.00602 | 0.0572 |
| 18 | `levels__dist_round_c` | 0.00574 | 0.0927 |
| 19 | `trend__macd` | 0.00569 | 0.0734 |
| 20 | `time__dow_sin` | 0.00564 | 0.0394 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `impulse__atr_pct_5` | 6.09 ⚠️ |
| `volatility__bb_width_20` | 5.65 ⚠️ |
| `microstructure__true_range_rel` | 5.53 ⚠️ |
| `volatility__atr_ratio_200` | 3.50 ✅ |
| `macd_extended__hist_energy_20` | 3.09 ✅ |
| `smart_money__eql_dist_50` | 2.85 ✅ |
| `levels__dist_roll120l` | 2.38 ✅ |
| `trend__macd` | 2.38 ✅ |
| `momentum__cci_14` | 2.07 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.87 ✅ |
| `regime__ret_kurt_50` | 1.70 ✅ |
| `levels__dist_pwh` | 1.47 ✅ |
| `strategy_metrics__ret_skew_24` | 1.23 ✅ |
| `smart_money__eql_count_20` | 1.22 ✅ |
| `prediction_proxy__ppx_flip_rate_48` | 1.21 ✅ |
| `levels__dist_round_c` | 1.20 ✅ |
| `returns__autocorr_1_50` | 1.17 ✅ |
| `time__dow_sin` | 1.10 ✅ |
| `time__dow_cos` | 1.10 ✅ |
| `impulse__range_expansion` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.25247, top_mi=0.1165, max_vif=6.09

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

![joint_levels_dist_pwh](plots/joint_levels_dist_pwh.png)

![joint_smart_money_eql_count_20](plots/joint_smart_money_eql_count_20.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
