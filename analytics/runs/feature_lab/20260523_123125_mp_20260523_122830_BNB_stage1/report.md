# Feature Lab: mp_20260523_122830_BNB_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **187**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_sin` | 0.01004 | 0.0105 |
| 2 | `multi_timeframe__1d_trend` | 0.00856 | 0.2127 |
| 3 | `multi_timeframe__1d_atr_pct` | 0.00539 | 0.2009 |
| 4 | `microstructure__cvd_change_50` | 0.00391 | 0.0146 |
| 5 | `regime__trend_strength_50` | 0.00338 | 0.0159 |
| 6 | `momentum__roc_10` | 0.00314 | 0.0162 |
| 7 | `volatility__gk_vol_30` | 0.00298 | 0.0339 |
| 8 | `time__hours_to_friday_8utc` | 0.00166 | 0.0143 |
| 9 | `multi_timeframe__4h_rsi_14` | 0.00132 | 0.4264 |
| 10 | `multi_timeframe__4h_adx` | 0.00126 | 0.4270 |
| 11 | `multi_timeframe__1d_ema_dist_20` | 0.00086 | 0.2075 |
| 12 | `time__is_weekend` | 0.00030 | 0.0104 |
| 13 | `volume__obv` | 0.00025 | 0.0564 |
| 14 | `time__dow_cos` | 0.00000 | 0.0165 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 8.09 ⚠️ |
| `regime__trend_strength_50` | 6.44 ⚠️ |
| `multi_timeframe__1d_trend` | 5.36 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 4.48 ✅ |
| `microstructure__cvd_change_50` | 2.71 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.62 ✅ |
| `volatility__gk_vol_30` | 2.09 ✅ |
| `volume__obv` | 1.85 ✅ |
| `momentum__roc_10` | 1.60 ✅ |
| `time__hours_to_friday_8utc` | 1.59 ✅ |
| `time__is_weekend` | 1.58 ✅ |
| `multi_timeframe__4h_adx` | 1.35 ✅ |
| `time__dow_cos` | 1.08 ✅ |
| `time__dom_sin` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01004, top_mi=0.4270, max_vif=8.09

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

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)
