# Feature Lab: dtb_pp_extrema_xrp

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__macd_hist` | 0.02979 | 0.0982 |
| 2 | `levels__dist_roll24h` | 0.02122 | 0.1315 |
| 3 | `momentum__willr_14` | 0.01672 | 0.1103 |
| 4 | `sequence_patterns__dir_signature_8` | 0.01558 | 0.1063 |
| 5 | `prediction_proxy__ppx_momentum_24` | 0.01099 | 0.1534 |
| 6 | `impulse__ema5_slope` | 0.01030 | 0.1406 |
| 7 | `levels__dist_frac_h` | 0.00962 | 0.1159 |
| 8 | `macd_extended__macd_zscore_50` | 0.00909 | 0.0977 |
| 9 | `impulse__cvd_impulse_3` | 0.00746 | 0.0931 |
| 10 | `strategy_metrics__ret_skew_168` | 0.00630 | 0.0768 |
| 11 | `smart_money__fvg_bull_count_50` | 0.00363 | 0.1224 |
| 12 | `macd_extended__hist_velocity` | 0.00353 | 0.0910 |
| 13 | `impulse__mfi_5` | 0.00325 | 0.0931 |
| 14 | `impulse__rsi_3` | 0.00302 | 0.0920 |
| 15 | `prediction_proxy__ppx_consensus_12` | 0.00282 | 0.1787 |
| 16 | `levels__dist_frac_l` | 0.00270 | 0.1442 |
| 17 | `sequence_patterns__hl_count_20` | 0.00235 | 0.0746 |
| 18 | `levels__dist_roll24l` | 0.00145 | 0.0795 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `prediction_proxy__ppx_consensus_12` | 8.64 ⚠️ |
| `momentum__willr_14` | 7.76 ⚠️ |
| `impulse__ema5_slope` | 6.01 ⚠️ |
| `trend__macd_hist` | 5.98 ⚠️ |
| `macd_extended__macd_zscore_50` | 5.46 ⚠️ |
| `impulse__rsi_3` | 5.23 ⚠️ |
| `levels__dist_roll24h` | 4.00 ✅ |
| `levels__dist_roll24l` | 3.91 ✅ |
| `prediction_proxy__ppx_momentum_24` | 3.18 ✅ |
| `levels__dist_frac_h` | 2.88 ✅ |
| `levels__dist_frac_l` | 2.75 ✅ |
| `macd_extended__hist_velocity` | 2.42 ✅ |
| `sequence_patterns__hl_count_20` | 2.36 ✅ |
| `impulse__mfi_5` | 2.08 ✅ |
| `smart_money__fvg_bull_count_50` | 1.80 ✅ |
| `impulse__cvd_impulse_3` | 1.34 ✅ |
| `sequence_patterns__dir_signature_8` | 1.31 ✅ |
| `strategy_metrics__ret_skew_168` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02979, top_mi=0.1787, max_vif=8.64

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

![joint_levels_dist_roll24h](plots/joint_levels_dist_roll24h.png)

![joint_momentum_willr_14](plots/joint_momentum_willr_14.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
