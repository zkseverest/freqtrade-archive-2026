# Feature Lab: atr_hit_21_btc_rw1

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **62**
- After MI top-N: **30**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__atr_28` | 0.03121 | 0.0159 |
| 2 | `volatility__realized_vol_60` | 0.01598 | 0.0654 |
| 3 | `trend__ema_spread_50_200` | 0.01388 | 0.0246 |
| 4 | `regime__ret_kurt_50` | 0.01188 | 0.0357 |
| 5 | `regime__ret_skew_50` | 0.00942 | 0.0261 |
| 6 | `volatility__bb_width_50` | 0.00910 | 0.0270 |
| 7 | `regime__trend_strength_100` | 0.00807 | 0.0126 |
| 8 | `regime__hurst_50` | 0.00758 | 0.0148 |
| 9 | `volatility__gk_vol_30` | 0.00594 | 0.0296 |
| 10 | `momentum__cci_28` | 0.00558 | 0.0148 |
| 11 | `volatility__realized_vol_10` | 0.00144 | 0.0092 |
| 12 | `regime__vol_regime` | 0.00065 | 0.0307 |
| 13 | `returns__logret_lag_8` | 0.00059 | 0.0070 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_28` | 23.57 ❌ |
| `volatility__realized_vol_10` | 9.90 ⚠️ |
| `volatility__gk_vol_30` | 9.27 ⚠️ |
| `trend__ema_spread_50_200` | 9.06 ⚠️ |
| `volatility__realized_vol_60` | 8.69 ⚠️ |
| `regime__trend_strength_100` | 8.68 ⚠️ |
| `regime__vol_regime` | 5.60 ⚠️ |
| `volatility__bb_width_50` | 3.07 ✅ |
| `momentum__cci_28` | 1.34 ✅ |
| `regime__ret_kurt_50` | 1.33 ✅ |
| `regime__hurst_50` | 1.20 ✅ |
| `regime__ret_skew_50` | 1.17 ✅ |
| `returns__logret_lag_8` | 1.01 ✅ |

## Decision

**REWORK** — final=13, top_perm=0.03121, top_mi=0.0654, max_vif=23.57

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_trend_ema_spread_50_200](plots/joint_trend_ema_spread_50_200.png)

![joint_volatility_atr_28](plots/joint_volatility_atr_28.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
