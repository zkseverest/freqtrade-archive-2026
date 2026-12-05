# Feature Lab: mp_20260523_122830_POL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.02778 | 0.0775 |
| 2 | `returns__ret_lag_13` | 0.01978 | 0.0379 |
| 3 | `ichimoku__chikou_dist` | 0.01915 | 0.0460 |
| 4 | `returns__cum_ret_5` | 0.01145 | 0.0587 |
| 5 | `swing_position__dist_to_high_48` | 0.01128 | 0.0788 |
| 6 | `volatility__bb_width_50` | 0.00628 | 0.0595 |
| 7 | `volume__obv` | 0.00575 | 0.0297 |
| 8 | `sequence_patterns__hl_count_20` | 0.00543 | 0.0229 |
| 9 | `sequence_patterns__trend_structure_20` | 0.00477 | 0.0537 |
| 10 | `regime__choppiness_28` | 0.00460 | 0.0464 |
| 11 | `momentum__rsi_50` | 0.00456 | 0.0340 |
| 12 | `trend__dmn_14` | 0.00378 | 0.0429 |
| 13 | `volume__mfi_14` | 0.00332 | 0.0217 |
| 14 | `sequence_patterns__inside_bar_density_10` | 0.00253 | 0.0247 |
| 15 | `macd_extended__hist_acceleration` | 0.00159 | 0.0210 |
| 16 | `trend__macd` | 0.00123 | 0.0448 |
| 17 | `time__month_cos` | 0.00112 | 0.0441 |
| 18 | `swing_position__dist_to_low_240` | 0.00112 | 0.0304 |
| 19 | `ichimoku__price_vs_cloud` | 0.00073 | 0.0331 |
| 20 | `macd_extended__divergence_5` | 0.00026 | 0.0411 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__trend_structure_20` | 8.10 ⚠️ |
| `sequence_patterns__hl_count_20` | 7.21 ⚠️ |
| `momentum__rsi_50` | 6.73 ⚠️ |
| `trend__macd` | 5.61 ⚠️ |
| `trend__dmn_14` | 4.50 ✅ |
| `ichimoku__chikou_dist` | 4.18 ✅ |
| `volatility__bb_width_50` | 3.97 ✅ |
| `ichimoku__price_vs_cloud` | 3.19 ✅ |
| `swing_position__dist_to_high_48` | 3.01 ✅ |
| `multi_timeframe__4h_atr_pct` | 2.80 ✅ |
| `macd_extended__hist_acceleration` | 2.58 ✅ |
| `volume__mfi_14` | 2.37 ✅ |
| `returns__cum_ret_5` | 1.78 ✅ |
| `swing_position__dist_to_low_240` | 1.59 ✅ |
| `volume__obv` | 1.57 ✅ |
| `regime__choppiness_28` | 1.45 ✅ |
| `time__month_cos` | 1.42 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.40 ✅ |
| `returns__ret_lag_13` | 1.13 ✅ |
| `macd_extended__divergence_5` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02778, top_mi=0.0788, max_vif=8.10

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

![joint_ichimoku_chikou_dist](plots/joint_ichimoku_chikou_dist.png)

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_returns_ret_lag_13](plots/joint_returns_ret_lag_13.png)
