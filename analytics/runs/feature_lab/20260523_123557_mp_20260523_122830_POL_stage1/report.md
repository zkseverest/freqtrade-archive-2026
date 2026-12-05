# Feature Lab: mp_20260523_122830_POL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **224**
- After correlation prune: **188**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_high_240` | 0.00956 | 0.0142 |
| 2 | `volatility__atr_28` | 0.00881 | 0.0174 |
| 3 | `volatility__realized_vol_60` | 0.00839 | 0.0414 |
| 4 | `swing_position__dist_to_low_240` | 0.00569 | 0.0108 |
| 5 | `volume__obv` | 0.00548 | 0.0470 |
| 6 | `multi_timeframe__1d_ema_dist_20` | 0.00357 | 0.1997 |
| 7 | `time__dow_sin` | 0.00319 | 0.0157 |
| 8 | `ichimoku__price_to_cloud_top` | 0.00284 | 0.0162 |
| 9 | `microstructure__cvd_change_20` | 0.00229 | 0.0179 |
| 10 | `macd_extended__hist_energy_20` | 0.00208 | 0.0191 |
| 11 | `regime__choppiness_28` | 0.00196 | 0.0101 |
| 12 | `time__dom_cos` | 0.00144 | 0.0157 |
| 13 | `multi_timeframe__1d_trend` | 0.00113 | 0.1897 |
| 14 | `time__dom_sin` | 0.00092 | 0.0291 |
| 15 | `multi_timeframe__4h_ema_dist_20` | 0.00041 | 0.4131 |
| 16 | `volatility__atr_ratio_200` | 0.00010 | 0.0114 |
| 17 | `regime__is_strong_trend` | 0.00000 | 0.0175 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_28` | 7.98 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 7.16 ⚠️ |
| `multi_timeframe__4h_ema_dist_20` | 5.27 ⚠️ |
| `volatility__realized_vol_60` | 4.97 ✅ |
| `volatility__atr_ratio_200` | 4.53 ✅ |
| `multi_timeframe__1d_trend` | 3.41 ✅ |
| `ichimoku__price_to_cloud_top` | 3.35 ✅ |
| `macd_extended__hist_energy_20` | 3.06 ✅ |
| `swing_position__dist_to_high_240` | 2.41 ✅ |
| `swing_position__dist_to_low_240` | 1.69 ✅ |
| `microstructure__cvd_change_20` | 1.67 ✅ |
| `volume__obv` | 1.63 ✅ |
| `regime__choppiness_28` | 1.37 ✅ |
| `regime__is_strong_trend` | 1.36 ✅ |
| `time__dow_sin` | 1.11 ✅ |
| `time__dom_cos` | 1.10 ✅ |
| `time__dom_sin` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.00956, top_mi=0.4131, max_vif=7.98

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

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)

![joint_volatility_atr_28](plots/joint_volatility_atr_28.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
