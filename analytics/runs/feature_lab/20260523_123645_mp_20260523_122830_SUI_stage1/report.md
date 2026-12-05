# Feature Lab: mp_20260523_122830_SUI_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.01764 | 0.4374 |
| 2 | `trend__macd_hist` | 0.00960 | 0.0125 |
| 3 | `multi_timeframe__1d_ema_dist_20` | 0.00954 | 0.2068 |
| 4 | `volatility__realized_vol_30` | 0.00897 | 0.0425 |
| 5 | `time__dom_cos` | 0.00727 | 0.0123 |
| 6 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00563 | 0.0191 |
| 7 | `multi_timeframe__1d_trend` | 0.00314 | 0.2153 |
| 8 | `time__is_europe` | 0.00182 | 0.0130 |
| 9 | `volatility__gk_vol_30` | 0.00176 | 0.0177 |
| 10 | `macd_extended__signal_zscore_50` | 0.00164 | 0.0191 |
| 11 | `regime__choppiness_14` | 0.00130 | 0.0108 |
| 12 | `volatility__realized_vol_10` | 0.00128 | 0.0341 |
| 13 | `sequence_patterns__range_expansion_5_20` | 0.00094 | 0.0180 |
| 14 | `regime__trend_strength_50` | 0.00062 | 0.0206 |
| 15 | `regime__is_trending` | 0.00060 | 0.0114 |
| 16 | `macd_extended__divergence_5` | 0.00044 | 0.0163 |
| 17 | `time__hour_sin` | 0.00004 | 0.0179 |
| 18 | `sequence_patterns__is_wr4` | 0.00000 | 0.0191 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 5.89 ⚠️ |
| `volatility__realized_vol_30` | 5.79 ⚠️ |
| `regime__trend_strength_50` | 5.04 ⚠️ |
| `multi_timeframe__1d_trend` | 4.11 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.18 ✅ |
| `macd_extended__signal_zscore_50` | 3.00 ✅ |
| `volatility__realized_vol_10` | 2.98 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.87 ✅ |
| `volatility__gk_vol_30` | 1.88 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.51 ✅ |
| `trend__macd_hist` | 1.32 ✅ |
| `regime__choppiness_14` | 1.26 ✅ |
| `time__hour_sin` | 1.20 ✅ |
| `regime__is_trending` | 1.17 ✅ |
| `time__is_europe` | 1.08 ✅ |
| `macd_extended__divergence_5` | 1.07 ✅ |
| `time__dom_cos` | 1.03 ✅ |
| `sequence_patterns__is_wr4` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01764, top_mi=0.4374, max_vif=5.89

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
