# Feature Lab: dtd_pp_bbw_sui

**Target:** `bb_width_change` {'bb_period': 20, 'bb_std': 2.0, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__bb_width_20` | 0.15552 | 0.2413 |
| 2 | `time__hours_to_friday_8utc` | 0.03546 | 0.0798 |
| 3 | `levels__dist_pdl` | 0.01433 | 0.1226 |
| 4 | `smart_money__fvg_bull_support_dist` | 0.01341 | 0.0853 |
| 5 | `strategy_metrics__max_dd_24` | 0.01163 | 0.0822 |
| 6 | `regime__vol_regime` | 0.01125 | 0.1128 |
| 7 | `volume__mfi_14` | 0.01042 | 0.1457 |
| 8 | `swing_position__dist_to_low_240` | 0.00894 | 0.0901 |
| 9 | `trend__dmn_14` | 0.00891 | 0.0886 |
| 10 | `time__hour_sin` | 0.00857 | 0.1090 |
| 11 | `momentum__stoch_d_21` | 0.00559 | 0.0908 |
| 12 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00516 | 0.0838 |
| 13 | `regime__trend_strength_100` | 0.00476 | 0.0937 |
| 14 | `levels__dist_pdh` | 0.00437 | 0.0775 |
| 15 | `prediction_proxy__ppx_uncertainty_24` | 0.00371 | 0.0892 |
| 16 | `regime__choppiness_14` | 0.00315 | 0.1268 |
| 17 | `smart_money__ob_bull_dist` | 0.00287 | 0.0765 |
| 18 | `divergence__div_corr_rsi14_10` | 0.00273 | 0.0901 |
| 19 | `trend__macd` | 0.00258 | 0.1653 |
| 20 | `macd_extended__macd_zscore_50` | 0.00250 | 0.1541 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__max_dd_24` | 5.97 ⚠️ |
| `levels__dist_pdh` | 5.59 ⚠️ |
| `macd_extended__macd_zscore_50` | 5.19 ⚠️ |
| `trend__macd` | 4.91 ✅ |
| `volatility__bb_width_20` | 4.61 ✅ |
| `momentum__stoch_d_21` | 4.53 ✅ |
| `trend__dmn_14` | 4.32 ✅ |
| `smart_money__fvg_bull_support_dist` | 3.70 ✅ |
| `levels__dist_pdl` | 3.05 ✅ |
| `volume__mfi_14` | 3.02 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.44 ✅ |
| `regime__trend_strength_100` | 2.40 ✅ |
| `divergence__div_corr_rsi14_10` | 2.30 ✅ |
| `regime__vol_regime` | 2.10 ✅ |
| `regime__choppiness_14` | 2.02 ✅ |
| `prediction_proxy__ppx_uncertainty_24` | 1.89 ✅ |
| `swing_position__dist_to_low_240` | 1.26 ✅ |
| `time__hours_to_friday_8utc` | 1.18 ✅ |
| `smart_money__ob_bull_dist` | 1.11 ✅ |
| `time__hour_sin` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.15552, top_mi=0.2413, max_vif=5.97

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

![joint_levels_dist_pdl](plots/joint_levels_dist_pdl.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)
