# Feature Lab: mp_20260523_122830_TON_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **191**
- After MI top-N: **60**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_adx` | 0.01413 | 0.4275 |
| 2 | `volatility__atr_28` | 0.01043 | 0.0231 |
| 3 | `multi_timeframe__1d_ema_dist_20` | 0.00914 | 0.1974 |
| 4 | `trend__adx_14` | 0.00698 | 0.0152 |
| 5 | `macd_extended__hist_energy_20` | 0.00508 | 0.0142 |
| 6 | `microstructure__cvd_change_50` | 0.00390 | 0.0189 |
| 7 | `regime__trend_strength_100` | 0.00319 | 0.0270 |
| 8 | `macd_extended__macd_zscore_50` | 0.00298 | 0.0125 |
| 9 | `multi_timeframe__4h_rsi_14` | 0.00240 | 0.4233 |
| 10 | `ichimoku__senkou_a_vs_b` | 0.00135 | 0.0329 |
| 11 | `volatility__realized_vol_30` | 0.00133 | 0.0539 |
| 12 | `ichimoku__cloud_thickness` | 0.00128 | 0.0220 |
| 13 | `macd_extended__bars_since_macd_zero_cross` | 0.00091 | 0.0161 |
| 14 | `sequence_patterns__inside_bar_density_20` | 0.00065 | 0.0202 |
| 15 | `trend__adx_28` | 0.00035 | 0.0167 |
| 16 | `regime__is_strong_trend` | 0.00001 | 0.0134 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.37 ⚠️ |
| `volatility__realized_vol_30` | 6.95 ⚠️ |
| `trend__adx_28` | 6.73 ⚠️ |
| `volatility__atr_28` | 6.25 ⚠️ |
| `regime__trend_strength_100` | 5.40 ⚠️ |
| `trend__adx_14` | 4.83 ✅ |
| `macd_extended__macd_zscore_50` | 4.31 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 3.35 ✅ |
| `multi_timeframe__4h_adx` | 3.27 ✅ |
| `macd_extended__hist_energy_20` | 2.62 ✅ |
| `regime__is_strong_trend` | 2.43 ✅ |
| `microstructure__cvd_change_50` | 1.71 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.50 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.35 ✅ |
| `ichimoku__cloud_thickness` | 1.25 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.01413, top_mi=0.4275, max_vif=8.37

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

![joint_multi_timeframe_1d_ema_dist_20](plots/joint_multi_timeframe_1d_ema_dist_20.png)

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_volatility_atr_28](plots/joint_volatility_atr_28.png)
