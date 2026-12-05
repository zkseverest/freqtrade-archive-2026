# Feature Lab: atr_hit_21_btc_rw3

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **62**
- After MI top-N: **30**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_60` | 0.01598 | 0.0654 |
| 2 | `trend__ema_spread_50_200` | 0.01388 | 0.0246 |
| 3 | `regime__ret_kurt_50` | 0.01188 | 0.0357 |
| 4 | `regime__ret_skew_50` | 0.00942 | 0.0261 |
| 5 | `volatility__bb_width_50` | 0.00910 | 0.0270 |
| 6 | `regime__trend_strength_100` | 0.00807 | 0.0126 |
| 7 | `regime__hurst_50` | 0.00758 | 0.0148 |
| 8 | `volatility__gk_vol_30` | 0.00594 | 0.0296 |
| 9 | `momentum__cci_28` | 0.00558 | 0.0148 |
| 10 | `volatility__realized_vol_10` | 0.00144 | 0.0092 |
| 11 | `regime__vol_regime` | 0.00065 | 0.0307 |
| 12 | `returns__logret_lag_8` | 0.00059 | 0.0070 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_spread_50_200` | 8.77 ⚠️ |
| `regime__trend_strength_100` | 8.65 ⚠️ |
| `volatility__realized_vol_10` | 8.43 ⚠️ |
| `regime__vol_regime` | 5.24 ⚠️ |
| `volatility__realized_vol_60` | 5.09 ⚠️ |
| `volatility__gk_vol_30` | 4.59 ✅ |
| `volatility__bb_width_50` | 3.07 ✅ |
| `momentum__cci_28` | 1.34 ✅ |
| `regime__hurst_50` | 1.19 ✅ |
| `regime__ret_skew_50` | 1.17 ✅ |
| `regime__ret_kurt_50` | 1.09 ✅ |
| `returns__logret_lag_8` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.01598, top_mi=0.0654, max_vif=8.77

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_trend_ema_spread_50_200](plots/joint_trend_ema_spread_50_200.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
