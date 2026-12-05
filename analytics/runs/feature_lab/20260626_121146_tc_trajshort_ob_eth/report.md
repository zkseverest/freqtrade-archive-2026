# Feature Lab: tc_trajshort_ob_eth

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **438**
- After correlation prune: **322**
- After MI top-N: **50**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `smart_money__fvg_bull_count_50` | 0.03508 | 0.0554 |
| 2 | `volume__obv_change_10` | 0.01671 | 0.0599 |
| 3 | `microstructure__cvd_change_20` | 0.01558 | 0.0505 |
| 4 | `volume__mfi_28` | 0.01010 | 0.0556 |
| 5 | `impulse__ema5_slope` | 0.00860 | 0.1327 |
| 6 | `microstructure__cvd_change_50` | 0.00533 | 0.1045 |
| 7 | `prediction_proxy__ppx_flip_rate_24` | 0.00454 | 0.0683 |
| 8 | `returns__cum_ret_50` | 0.00418 | 0.0505 |
| 9 | `volatility__bb_width_50` | 0.00413 | 0.1277 |
| 10 | `ichimoku__price_to_cloud_bot` | 0.00321 | 0.0562 |
| 11 | `multi_timeframe__4h_adx` | 0.00253 | 0.0852 |
| 12 | `trend__adx_14` | 0.00241 | 0.0811 |
| 13 | `returns__autocorr_1_50` | 0.00224 | 0.0962 |
| 14 | `levels__dist_pwh` | 0.00077 | 0.0906 |
| 15 | `ichimoku__price_vs_cloud` | 0.00057 | 0.0518 |
| 16 | `divergence__div_corr_rsi14_24` | 0.00031 | 0.0635 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__cum_ret_50` | 4.73 ✅ |
| `ichimoku__price_to_cloud_bot` | 4.51 ✅ |
| `microstructure__cvd_change_50` | 3.29 ✅ |
| `microstructure__cvd_change_20` | 2.70 ✅ |
| `ichimoku__price_vs_cloud` | 2.51 ✅ |
| `volume__mfi_28` | 1.99 ✅ |
| `smart_money__fvg_bull_count_50` | 1.70 ✅ |
| `volatility__bb_width_50` | 1.66 ✅ |
| `impulse__ema5_slope` | 1.42 ✅ |
| `divergence__div_corr_rsi14_24` | 1.34 ✅ |
| `levels__dist_pwh` | 1.21 ✅ |
| `volume__obv_change_10` | 1.16 ✅ |
| `trend__adx_14` | 1.15 ✅ |
| `prediction_proxy__ppx_flip_rate_24` | 1.11 ✅ |
| `multi_timeframe__4h_adx` | 1.08 ✅ |
| `returns__autocorr_1_50` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.03508, top_mi=0.1327, max_vif=4.73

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

![joint_smart_money_fvg_bull_count_50](plots/joint_smart_money_fvg_bull_count_50.png)

![joint_volume_obv_change_10](plots/joint_volume_obv_change_10.png)
