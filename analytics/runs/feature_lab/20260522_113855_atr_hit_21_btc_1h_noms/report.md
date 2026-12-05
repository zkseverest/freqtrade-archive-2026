# Feature Lab: atr_hit_21_btc_1h_noms

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **135**
- After quality filter: **135**
- After correlation prune: **92**
- After MI top-N: **40**
- After permutation importance: **11**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_adx` | 0.00979 | 0.4231 |
| 2 | `regime__ret_kurt_50` | 0.00636 | 0.0395 |
| 3 | `trend__adx_14` | 0.00606 | 0.0120 |
| 4 | `time__dow_sin` | 0.00532 | 0.0403 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00378 | 0.0213 |
| 6 | `volatility__bb_width_50` | 0.00338 | 0.0303 |
| 7 | `regime__vol_regime` | 0.00285 | 0.0323 |
| 8 | `regime__hurst_50` | 0.00158 | 0.0198 |
| 9 | `swing_position__dist_to_low_240` | 0.00105 | 0.0089 |
| 10 | `time__is_us` | 0.00033 | 0.0092 |
| 11 | `returns__logret_lag_8` | 0.00010 | 0.0131 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.60 ✅ |
| `volatility__bb_width_50` | 1.84 ✅ |
| `regime__vol_regime` | 1.66 ✅ |
| `trend__adx_14` | 1.61 ✅ |
| `swing_position__dist_to_low_240` | 1.43 ✅ |
| `multi_timeframe__4h_adx` | 1.36 ✅ |
| `time__dow_sin` | 1.35 ✅ |
| `regime__hurst_50` | 1.14 ✅ |
| `regime__ret_kurt_50` | 1.06 ✅ |
| `time__is_us` | 1.01 ✅ |
| `returns__logret_lag_8` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=11, top_perm=0.00979, top_mi=0.4231, max_vif=2.60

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_trend_adx_14](plots/joint_trend_adx_14.png)
