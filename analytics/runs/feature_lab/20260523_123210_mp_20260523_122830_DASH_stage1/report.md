# Feature Lab: mp_20260523_122830_DASH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **194**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__gk_vol_30` | 0.03572 | 0.0387 |
| 2 | `returns__zscore_100` | 0.01611 | 0.0177 |
| 3 | `regime__trend_strength_100` | 0.01504 | 0.0295 |
| 4 | `volatility__atr_ratio_50` | 0.01061 | 0.0130 |
| 5 | `multi_timeframe__4h_adx` | 0.00777 | 0.3934 |
| 6 | `multi_timeframe__4h_rsi_14` | 0.00709 | 0.3927 |
| 7 | `multi_timeframe__1d_trend` | 0.00501 | 0.2280 |
| 8 | `volatility__atr_ratio_200` | 0.00328 | 0.0113 |
| 9 | `regime__ret_skew_50` | 0.00312 | 0.0222 |
| 10 | `volume__vol_zscore_100` | 0.00275 | 0.0146 |
| 11 | `regime__choppiness_28` | 0.00234 | 0.0201 |
| 12 | `sequence_patterns__lh_count_20` | 0.00111 | 0.0113 |
| 13 | `ichimoku__tk_spread` | 0.00108 | 0.0161 |
| 14 | `returns__ret_lag_8` | 0.00071 | 0.0190 |
| 15 | `sequence_patterns__bullish_share_8` | 0.00061 | 0.0138 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 8.01 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 6.24 ⚠️ |
| `returns__zscore_100` | 5.60 ⚠️ |
| `volatility__atr_ratio_50` | 5.55 ⚠️ |
| `regime__trend_strength_100` | 3.26 ✅ |
| `volatility__gk_vol_30` | 3.14 ✅ |
| `multi_timeframe__1d_trend` | 2.52 ✅ |
| `sequence_patterns__lh_count_20` | 2.38 ✅ |
| `ichimoku__tk_spread` | 2.24 ✅ |
| `regime__ret_skew_50` | 1.51 ✅ |
| `multi_timeframe__4h_adx` | 1.40 ✅ |
| `volume__vol_zscore_100` | 1.38 ✅ |
| `sequence_patterns__bullish_share_8` | 1.36 ✅ |
| `regime__choppiness_28` | 1.22 ✅ |
| `returns__ret_lag_8` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.03572, top_mi=0.3934, max_vif=8.01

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

![joint_regime_trend_strength_100](plots/joint_regime_trend_strength_100.png)

![joint_returns_zscore_100](plots/joint_returns_zscore_100.png)

![joint_volatility_gk_vol_30](plots/joint_volatility_gk_vol_30.png)
