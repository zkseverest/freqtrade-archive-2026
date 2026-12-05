# Feature Lab: dtb_pp_extrema_sui

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **315**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `impulse__ema5_slope` | 0.03748 | 0.1293 |
| 2 | `volume__mfi_14` | 0.02265 | 0.1588 |
| 3 | `momentum__roc_10` | 0.01239 | 0.1375 |
| 4 | `sequence_patterns__trend_structure_10` | 0.01232 | 0.2202 |
| 5 | `levels__dist_frac_l` | 0.00953 | 0.1265 |
| 6 | `volume__obv_change_10` | 0.00907 | 0.1554 |
| 7 | `levels__dist_frac_h` | 0.00681 | 0.1488 |
| 8 | `prediction_proxy__ppx_momentum_24` | 0.00630 | 0.1215 |
| 9 | `sequence_patterns__dir_signature_8` | 0.00601 | 0.1204 |
| 10 | `ichimoku__tk_spread` | 0.00571 | 0.1524 |
| 11 | `trend__dmn_14` | 0.00565 | 0.1908 |
| 12 | `volume__eom_14` | 0.00485 | 0.2463 |
| 13 | `impulse__rsi_3` | 0.00411 | 0.1173 |
| 14 | `regime__hurst_50` | 0.00397 | 0.1030 |
| 15 | `prediction_proxy__ppx_consensus_12` | 0.00395 | 0.1988 |
| 16 | `sequence_patterns__trend_structure_20` | 0.00316 | 0.1521 |
| 17 | `smart_money__ob_bear_dist` | 0.00240 | 0.1132 |
| 18 | `momentum__roc_20` | 0.00165 | 0.1336 |
| 19 | `swing_position__dist_to_low_16` | 0.00164 | 0.1525 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `prediction_proxy__ppx_consensus_12` | 8.47 ⚠️ |
| `momentum__roc_10` | 7.50 ⚠️ |
| `momentum__roc_20` | 6.68 ⚠️ |
| `ichimoku__tk_spread` | 4.98 ✅ |
| `sequence_patterns__trend_structure_20` | 4.60 ✅ |
| `sequence_patterns__trend_structure_10` | 4.59 ✅ |
| `swing_position__dist_to_low_16` | 4.16 ✅ |
| `volume__mfi_14` | 3.79 ✅ |
| `trend__dmn_14` | 3.39 ✅ |
| `levels__dist_frac_l` | 3.05 ✅ |
| `prediction_proxy__ppx_momentum_24` | 2.98 ✅ |
| `impulse__ema5_slope` | 2.56 ✅ |
| `volume__eom_14` | 2.48 ✅ |
| `levels__dist_frac_h` | 2.37 ✅ |
| `impulse__rsi_3` | 2.23 ✅ |
| `sequence_patterns__dir_signature_8` | 1.31 ✅ |
| `smart_money__ob_bear_dist` | 1.11 ✅ |
| `regime__hurst_50` | 1.09 ✅ |
| `volume__obv_change_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.03748, top_mi=0.2463, max_vif=8.47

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

![joint_impulse_ema5_slope](plots/joint_impulse_ema5_slope.png)

![joint_momentum_roc_10](plots/joint_momentum_roc_10.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
