# Feature Lab: ppx_compete_btc

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **70**
- After quality filter: **70**
- After correlation prune: **49**
- After MI top-N: **40**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__cum_ret_20` | 0.02990 | 0.0166 |
| 2 | `volatility__realized_vol_30` | 0.01116 | 0.0237 |
| 3 | `volatility__atr_28` | 0.01079 | 0.0088 |
| 4 | `returns__logret_lag_3` | 0.00986 | 0.0241 |
| 5 | `prediction_proxy__ppx_uncertainty_24` | 0.00874 | 0.0351 |
| 6 | `regime__is_trending` | 0.00842 | 0.0078 |
| 7 | `volatility__bb_width_50` | 0.00822 | 0.0041 |
| 8 | `returns__cum_ret_5` | 0.00765 | 0.0135 |
| 9 | `prediction_proxy__ppx_momentum_12` | 0.00664 | 0.0003 |
| 10 | `prediction_proxy__ppx_uncertainty_96` | 0.00346 | 0.0000 |
| 11 | `returns__ret_lag_2` | 0.00230 | 0.0169 |
| 12 | `prediction_proxy__ppx_flip_rate_96` | 0.00212 | 0.0088 |
| 13 | `volatility__atr_ratio_200` | 0.00195 | 0.0032 |
| 14 | `volatility__bb_width_20` | 0.00052 | 0.0011 |
| 15 | `regime__trend_strength_100` | 0.00046 | 0.0010 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_30` | 6.21 ⚠️ |
| `volatility__atr_28` | 5.70 ⚠️ |
| `volatility__bb_width_50` | 4.66 ✅ |
| `volatility__bb_width_20` | 2.66 ✅ |
| `volatility__atr_ratio_200` | 2.07 ✅ |
| `returns__cum_ret_5` | 2.01 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.72 ✅ |
| `regime__is_trending` | 1.63 ✅ |
| `returns__cum_ret_20` | 1.45 ✅ |
| `prediction_proxy__ppx_uncertainty_24` | 1.43 ✅ |
| `regime__trend_strength_100` | 1.33 ✅ |
| `returns__logret_lag_3` | 1.32 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.28 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.22 ✅ |
| `returns__ret_lag_2` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.02990, top_mi=0.0351, max_vif=6.21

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

![joint_returns_cum_ret_20](plots/joint_returns_cum_ret_20.png)

![joint_volatility_atr_28](plots/joint_volatility_atr_28.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
