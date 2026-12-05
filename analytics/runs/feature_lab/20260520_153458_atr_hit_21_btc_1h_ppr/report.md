# Feature Lab: atr_hit_21_btc_1h_ppr

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **60**
- After MI top-N: **30**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.03898 | 0.0166 |
| 2 | `trend__adx_14` | 0.01097 | 0.0306 |
| 3 | `regime__choppiness_14` | 0.01074 | 0.0075 |
| 4 | `momentum__roc_10` | 0.00812 | 0.0262 |
| 5 | `returns__logret_lag_3` | 0.00771 | 0.0233 |
| 6 | `volatility__realized_vol_30` | 0.00692 | 0.0235 |
| 7 | `regime__trend_strength_50` | 0.00630 | 0.0461 |
| 8 | `trend__ema_spread_50_200` | 0.00333 | 0.0070 |
| 9 | `volatility__gk_vol_30` | 0.00282 | 0.0455 |
| 10 | `volatility__atr_28` | 0.00250 | 0.0088 |
| 11 | `returns__cum_ret_5` | 0.00094 | 0.0129 |
| 12 | `momentum__cci_28` | 0.00076 | 0.0134 |
| 13 | `momentum__rsi_28` | 0.00074 | 0.0105 |
| 14 | `trend__supertrend_dir` | 0.00001 | 0.0469 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__gk_vol_30` | 9.48 ⚠️ |
| `volatility__atr_28` | 9.43 ⚠️ |
| `momentum__rsi_28` | 7.97 ⚠️ |
| `volatility__realized_vol_30` | 5.53 ⚠️ |
| `regime__trend_strength_50` | 4.91 ✅ |
| `momentum__roc_20` | 3.35 ✅ |
| `momentum__roc_10` | 2.87 ✅ |
| `trend__ema_spread_50_200` | 2.46 ✅ |
| `returns__cum_ret_5` | 2.22 ✅ |
| `trend__supertrend_dir` | 2.06 ✅ |
| `trend__adx_14` | 1.31 ✅ |
| `momentum__cci_28` | 1.25 ✅ |
| `returns__logret_lag_3` | 1.23 ✅ |
| `regime__choppiness_14` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03898, top_mi=0.0469, max_vif=9.48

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

![joint_momentum_roc_20](plots/joint_momentum_roc_20.png)

![joint_regime_choppiness_14](plots/joint_regime_choppiness_14.png)

![joint_trend_adx_14](plots/joint_trend_adx_14.png)
