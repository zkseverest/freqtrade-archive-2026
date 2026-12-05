# Feature Lab: atr_hit_21_btc_rw2

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **44**
- After MI top-N: **35**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.01611 | 0.0261 |
| 2 | `trend__ema_spread_50_200` | 0.00883 | 0.0246 |
| 3 | `regime__ret_kurt_50` | 0.00713 | 0.0356 |
| 4 | `volatility__bb_width_50` | 0.00694 | 0.0270 |
| 5 | `trend__macd_hist` | 0.00654 | 0.0024 |
| 6 | `regime__hurst_50` | 0.00543 | 0.0148 |
| 7 | `volatility__atr_28` | 0.00385 | 0.0159 |
| 8 | `volatility__realized_vol_10` | 0.00320 | 0.0092 |
| 9 | `trend__adx_28` | 0.00291 | 0.0111 |
| 10 | `regime__choppiness_14` | 0.00174 | 0.0006 |
| 11 | `regime__trend_strength_50` | 0.00130 | 0.0008 |
| 12 | `momentum__cci_21` | 0.00118 | 0.0050 |
| 13 | `momentum__rsi_50` | 0.00116 | 0.0051 |
| 14 | `trend__adx_14` | 0.00095 | 0.0091 |
| 15 | `momentum__rsi_21` | 0.00048 | 0.0023 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 30.37 ❌ |
| `momentum__rsi_21` | 19.67 ❌ |
| `regime__trend_strength_50` | 7.22 ⚠️ |
| `trend__ema_spread_50_200` | 5.33 ⚠️ |
| `volatility__atr_28` | 4.92 ✅ |
| `volatility__bb_width_50` | 4.55 ✅ |
| `trend__macd_hist` | 3.74 ✅ |
| `trend__adx_14` | 3.30 ✅ |
| `trend__adx_28` | 2.50 ✅ |
| `volatility__realized_vol_10` | 2.47 ✅ |
| `regime__ret_skew_50` | 1.44 ✅ |
| `momentum__cci_21` | 1.40 ✅ |
| `regime__choppiness_14` | 1.37 ✅ |
| `regime__hurst_50` | 1.24 ✅ |
| `regime__ret_kurt_50` | 1.13 ✅ |

## Decision

**REWORK** — final=15, top_perm=0.01611, top_mi=0.0356, max_vif=30.37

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_trend_ema_spread_50_200](plots/joint_trend_ema_spread_50_200.png)
