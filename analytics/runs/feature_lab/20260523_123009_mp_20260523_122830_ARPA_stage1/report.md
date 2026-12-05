# Feature Lab: mp_20260523_122830_ARPA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **222**
- After correlation prune: **195**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.00750 | 0.4249 |
| 2 | `time__dom_cos` | 0.00717 | 0.0135 |
| 3 | `momentum__cci_28` | 0.00690 | 0.0139 |
| 4 | `time__dow_sin` | 0.00620 | 0.0227 |
| 5 | `volatility__realized_vol_30` | 0.00584 | 0.0695 |
| 6 | `multi_timeframe__1d_trend` | 0.00562 | 0.2146 |
| 7 | `ichimoku__price_to_cloud_top` | 0.00444 | 0.0163 |
| 8 | `trend__ema_spread_50_200` | 0.00421 | 0.0395 |
| 9 | `microstructure__cvd_change_20` | 0.00361 | 0.0152 |
| 10 | `multi_timeframe__4h_ema_dist_20` | 0.00163 | 0.4196 |
| 11 | `regime__vol_regime` | 0.00150 | 0.0205 |
| 12 | `volatility__bb_width_20` | 0.00130 | 0.0204 |
| 13 | `volume__obv_change_50` | 0.00093 | 0.0254 |
| 14 | `momentum__rsi_50` | 0.00076 | 0.0191 |
| 15 | `volatility__realized_vol_60` | 0.00076 | 0.0863 |
| 16 | `regime__choppiness_28` | 0.00058 | 0.0174 |
| 17 | `volume__obv` | 0.00051 | 0.0772 |
| 18 | `time__dom_sin` | 0.00039 | 0.0235 |
| 19 | `regime__trend_strength_50` | 0.00020 | 0.0274 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 7.75 ⚠️ |
| `multi_timeframe__4h_ema_dist_20` | 7.18 ⚠️ |
| `regime__trend_strength_50` | 6.10 ⚠️ |
| `volatility__realized_vol_60` | 5.56 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 4.93 ✅ |
| `ichimoku__price_to_cloud_top` | 4.86 ✅ |
| `trend__ema_spread_50_200` | 4.35 ✅ |
| `volatility__realized_vol_30` | 3.98 ✅ |
| `volatility__bb_width_20` | 3.38 ✅ |
| `momentum__cci_28` | 2.58 ✅ |
| `regime__choppiness_28` | 2.46 ✅ |
| `multi_timeframe__1d_trend` | 1.81 ✅ |
| `regime__vol_regime` | 1.55 ✅ |
| `microstructure__cvd_change_20` | 1.51 ✅ |
| `volume__obv` | 1.17 ✅ |
| `volume__obv_change_50` | 1.11 ✅ |
| `time__dom_cos` | 1.10 ✅ |
| `time__dom_sin` | 1.08 ✅ |
| `time__dow_sin` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.00750, top_mi=0.4249, max_vif=7.75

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

![joint_momentum_cci_28](plots/joint_momentum_cci_28.png)

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)
