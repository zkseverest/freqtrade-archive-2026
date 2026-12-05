# Feature Lab: atr_hit_21_btc_1h_pinbar

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **59**
- After MI top-N: **30**
- After permutation importance: **8**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.01554 | 0.0115 |
| 2 | `regime__choppiness_28` | 0.01099 | 0.0427 |
| 3 | `returns__logret_lag_2` | 0.00837 | 0.0272 |
| 4 | `volatility__gk_vol_30` | 0.00646 | 0.0434 |
| 5 | `regime__trend_strength_100` | 0.00564 | 0.0221 |
| 6 | `trend__ema_dist_20` | 0.00503 | 0.0251 |
| 7 | `returns__logret_lag_3` | 0.00439 | 0.0181 |
| 8 | `regime__is_trending` | 0.00078 | 0.0694 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_20` | 5.20 ⚠️ |
| `momentum__roc_20` | 4.00 ✅ |
| `returns__logret_lag_2` | 1.49 ✅ |
| `returns__logret_lag_3` | 1.31 ✅ |
| `regime__choppiness_28` | 1.22 ✅ |
| `regime__is_trending` | 1.21 ✅ |
| `regime__trend_strength_100` | 1.18 ✅ |
| `volatility__gk_vol_30` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=8, top_perm=0.01554, top_mi=0.0694, max_vif=5.20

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

![joint_regime_choppiness_28](plots/joint_regime_choppiness_28.png)

![joint_returns_logret_lag_2](plots/joint_returns_logret_lag_2.png)
