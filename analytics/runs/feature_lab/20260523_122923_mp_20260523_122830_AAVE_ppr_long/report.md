# Feature Lab: mp_20260523_122830_AAVE_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__logret_lag_8` | 0.01751 | 0.0226 |
| 2 | `ichimoku__tk_spread` | 0.01275 | 0.0319 |
| 3 | `volume__obv` | 0.00860 | 0.0466 |
| 4 | `ichimoku__chikou_vs_cloud_top_26` | 0.00818 | 0.0533 |
| 5 | `momentum__roc_10` | 0.00586 | 0.0523 |
| 6 | `multi_timeframe__4h_price_vs_ema200` | 0.00480 | 0.0573 |
| 7 | `microstructure__close_position` | 0.00333 | 0.0259 |
| 8 | `volume__mfi_28` | 0.00326 | 0.0303 |
| 9 | `volume__mfi_14` | 0.00285 | 0.0567 |
| 10 | `volatility__gk_vol_30` | 0.00229 | 0.0392 |
| 11 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00176 | 0.0480 |
| 12 | `volatility__realized_vol_60` | 0.00145 | 0.0414 |
| 13 | `macd_extended__hist_acceleration` | 0.00026 | 0.0325 |
| 14 | `regime__trend_strength_100` | 0.00011 | 0.0303 |
| 15 | `ichimoku__price_vs_cloud` | 0.00007 | 0.0231 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_100` | 6.26 ⚠️ |
| `ichimoku__chikou_vs_cloud_top_26` | 5.74 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 3.75 ✅ |
| `volume__mfi_28` | 3.12 ✅ |
| `ichimoku__price_vs_cloud` | 3.11 ✅ |
| `volume__mfi_14` | 2.78 ✅ |
| `ichimoku__tk_spread` | 2.35 ✅ |
| `momentum__roc_10` | 2.31 ✅ |
| `volatility__realized_vol_60` | 2.26 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.15 ✅ |
| `volatility__gk_vol_30` | 1.78 ✅ |
| `macd_extended__hist_acceleration` | 1.66 ✅ |
| `volume__obv` | 1.56 ✅ |
| `returns__logret_lag_8` | 1.24 ✅ |
| `microstructure__close_position` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.01751, top_mi=0.0573, max_vif=6.26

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

![joint_ichimoku_tk_spread](plots/joint_ichimoku_tk_spread.png)

![joint_returns_logret_lag_8](plots/joint_returns_logret_lag_8.png)

![joint_volume_obv](plots/joint_volume_obv.png)
