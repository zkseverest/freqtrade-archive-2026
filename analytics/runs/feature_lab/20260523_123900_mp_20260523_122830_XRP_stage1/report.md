# Feature Lab: mp_20260523_122830_XRP_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__1d_trend` | 0.03543 | 0.2155 |
| 2 | `multi_timeframe__4h_adx` | 0.01267 | 0.4262 |
| 3 | `volume__obv_change_50` | 0.01060 | 0.0161 |
| 4 | `momentum__stoch_k_14` | 0.00673 | 0.0138 |
| 5 | `volatility__bb_width_50` | 0.00664 | 0.0219 |
| 6 | `trend__macd_hist` | 0.00440 | 0.0225 |
| 7 | `trend__dmn_28` | 0.00324 | 0.0124 |
| 8 | `time__dom_sin` | 0.00296 | 0.0166 |
| 9 | `swing_position__dist_to_low_120` | 0.00238 | 0.0190 |
| 10 | `multi_timeframe__1d_ema_dist_20` | 0.00184 | 0.2105 |
| 11 | `returns__ret_lag_3` | 0.00171 | 0.0162 |
| 12 | `momentum__cci_28` | 0.00154 | 0.0142 |
| 13 | `volume__vol_zscore_50` | 0.00102 | 0.0133 |
| 14 | `volume__vol_ratio_20` | 0.00099 | 0.0115 |
| 15 | `multi_timeframe__4h_ema_dist_20` | 0.00081 | 0.4306 |
| 16 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00065 | 0.0187 |
| 17 | `time__hour_cos` | 0.00054 | 0.0194 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume__vol_zscore_50` | 5.61 ⚠️ |
| `volume__vol_ratio_20` | 5.50 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 5.45 ⚠️ |
| `multi_timeframe__4h_ema_dist_20` | 4.56 ✅ |
| `trend__dmn_28` | 3.75 ✅ |
| `multi_timeframe__1d_trend` | 3.63 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.98 ✅ |
| `trend__macd_hist` | 2.56 ✅ |
| `momentum__stoch_k_14` | 2.35 ✅ |
| `momentum__cci_28` | 1.98 ✅ |
| `multi_timeframe__4h_adx` | 1.83 ✅ |
| `volatility__bb_width_50` | 1.76 ✅ |
| `swing_position__dist_to_low_120` | 1.59 ✅ |
| `returns__ret_lag_3` | 1.15 ✅ |
| `time__dom_sin` | 1.12 ✅ |
| `time__hour_cos` | 1.11 ✅ |
| `volume__obv_change_50` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.03543, top_mi=0.4306, max_vif=5.61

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

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
