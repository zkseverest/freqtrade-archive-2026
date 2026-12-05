# Feature Lab: dtb_pp_extrema_aave

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__macd_hist` | 0.03573 | 0.1866 |
| 2 | `prediction_proxy__ppx_momentum_24` | 0.03174 | 0.2471 |
| 3 | `macd_extended__hist_velocity` | 0.02435 | 0.1147 |
| 4 | `returns__zscore_20` | 0.01721 | 0.1909 |
| 5 | `levels__dist_frac_l` | 0.01616 | 0.1513 |
| 6 | `sequence_patterns__ll_count_10` | 0.01511 | 0.1250 |
| 7 | `volume__eom_14` | 0.01255 | 0.1934 |
| 8 | `sequence_patterns__dir_signature_8` | 0.01152 | 0.1504 |
| 9 | `multi_timeframe__4h_rsi_14` | 0.01086 | 0.0814 |
| 10 | `impulse__mfi_5` | 0.00799 | 0.0958 |
| 11 | `swing_position__dist_to_low_16` | 0.00787 | 0.1712 |
| 12 | `trend__dmn_14` | 0.00748 | 0.0926 |
| 13 | `prediction_proxy__ppx_consensus_12` | 0.00562 | 0.1680 |
| 14 | `sequence_patterns__bullish_share_8` | 0.00536 | 0.1648 |
| 15 | `swing_position__dist_to_low_48` | 0.00455 | 0.0770 |
| 16 | `sequence_patterns__same_dir_count_5` | 0.00401 | 0.1084 |
| 17 | `sequence_patterns__hh_count_10` | 0.00395 | 0.1728 |
| 18 | `volume__mfi_14` | 0.00358 | 0.1400 |
| 19 | `swing_position__dist_to_low_12` | 0.00347 | 0.1300 |
| 20 | `impulse__ema5_slope` | 0.00327 | 0.1462 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 9.14 ⚠️ |
| `trend__macd_hist` | 8.30 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 6.91 ⚠️ |
| `swing_position__dist_to_low_12` | 6.50 ⚠️ |
| `swing_position__dist_to_low_16` | 5.46 ⚠️ |
| `volume__mfi_14` | 4.74 ✅ |
| `impulse__ema5_slope` | 4.53 ✅ |
| `prediction_proxy__ppx_momentum_24` | 4.29 ✅ |
| `sequence_patterns__bullish_share_8` | 4.09 ✅ |
| `volume__eom_14` | 3.75 ✅ |
| `macd_extended__hist_velocity` | 3.70 ✅ |
| `trend__dmn_14` | 3.62 ✅ |
| `impulse__mfi_5` | 2.92 ✅ |
| `levels__dist_frac_l` | 2.90 ✅ |
| `sequence_patterns__dir_signature_8` | 2.86 ✅ |
| `multi_timeframe__4h_rsi_14` | 2.80 ✅ |
| `sequence_patterns__hh_count_10` | 2.36 ✅ |
| `sequence_patterns__ll_count_10` | 2.31 ✅ |
| `swing_position__dist_to_low_48` | 1.49 ✅ |
| `sequence_patterns__same_dir_count_5` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03573, top_mi=0.2471, max_vif=9.14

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

![joint_macd_extended_hist_velocity](plots/joint_macd_extended_hist_velocity.png)

![joint_prediction_proxy_ppx_momentum_24](plots/joint_prediction_proxy_ppx_momentum_24.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
