# Feature Lab: dtb_pp_extrema_eth

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **315**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__stoch_d_14` | 0.18300 | 0.2654 |
| 2 | `impulse__ema5_slope` | 0.03063 | 0.1657 |
| 3 | `trend__macd_hist` | 0.01598 | 0.1215 |
| 4 | `levels__cross_frac_l` | 0.01591 | 0.0986 |
| 5 | `smart_money__bos_low_dist_10` | 0.01335 | 0.0919 |
| 6 | `levels__dist_frac_l` | 0.01250 | 0.1462 |
| 7 | `smart_money__ob_bear_dist` | 0.00867 | 0.0902 |
| 8 | `ichimoku__tk_spread` | 0.00722 | 0.1203 |
| 9 | `trend__dmn_14` | 0.00379 | 0.1032 |
| 10 | `prediction_proxy__ppx_momentum_12` | 0.00357 | 0.0897 |
| 11 | `macd_extended__macd_zscore_50` | 0.00310 | 0.0945 |
| 12 | `volume__mfi_14` | 0.00294 | 0.1609 |
| 13 | `smart_money__ob_bear_age` | 0.00280 | 0.0861 |
| 14 | `impulse__mfi_5` | 0.00213 | 0.1657 |
| 15 | `sequence_patterns__trend_structure_5` | 0.00204 | 0.1662 |
| 16 | `sequence_patterns__ll_count_10` | 0.00187 | 0.1352 |
| 17 | `sequence_patterns__ll_count_20` | 0.00155 | 0.0843 |
| 18 | `momentum__rsi_7` | 0.00148 | 0.1468 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_7` | 7.12 ⚠️ |
| `momentum__stoch_d_14` | 6.41 ⚠️ |
| `smart_money__bos_low_dist_10` | 4.97 ✅ |
| `volume__mfi_14` | 4.87 ✅ |
| `macd_extended__macd_zscore_50` | 4.77 ✅ |
| `impulse__ema5_slope` | 4.45 ✅ |
| `trend__dmn_14` | 4.41 ✅ |
| `trend__macd_hist` | 3.98 ✅ |
| `impulse__mfi_5` | 3.94 ✅ |
| `prediction_proxy__ppx_momentum_12` | 3.87 ✅ |
| `ichimoku__tk_spread` | 3.39 ✅ |
| `levels__dist_frac_l` | 3.29 ✅ |
| `sequence_patterns__ll_count_10` | 3.12 ✅ |
| `sequence_patterns__trend_structure_5` | 3.11 ✅ |
| `sequence_patterns__ll_count_20` | 2.98 ✅ |
| `smart_money__ob_bear_age` | 2.05 ✅ |
| `smart_money__ob_bear_dist` | 1.64 ✅ |
| `levels__cross_frac_l` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.18300, top_mi=0.2654, max_vif=7.12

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

![joint_momentum_stoch_d_14](plots/joint_momentum_stoch_d_14.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
