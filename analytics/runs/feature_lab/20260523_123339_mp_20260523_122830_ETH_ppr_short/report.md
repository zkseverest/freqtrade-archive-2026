# Feature Lab: mp_20260523_122830_ETH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **168**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__gk_vol_30` | 0.01450 | 0.1507 |
| 2 | `momentum__roc_20` | 0.01357 | 0.0497 |
| 3 | `returns__ret_lag_1` | 0.00969 | 0.0788 |
| 4 | `swing_position__dist_to_high_120` | 0.00817 | 0.0360 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00588 | 0.0246 |
| 6 | `volatility__realized_vol_60` | 0.00540 | 0.0334 |
| 7 | `swing_position__swing_pos_48` | 0.00479 | 0.0170 |
| 8 | `momentum__roc_10` | 0.00396 | 0.0583 |
| 9 | `macd_extended__bars_since_hist_flip` | 0.00386 | 0.0459 |
| 10 | `regime__trend_strength_50` | 0.00351 | 0.0434 |
| 11 | `microstructure__body_ratio` | 0.00334 | 0.0632 |
| 12 | `time__month_sin` | 0.00296 | 0.0369 |
| 13 | `returns__zscore_100` | 0.00291 | 0.0287 |
| 14 | `time__dow_cos` | 0.00236 | 0.0240 |
| 15 | `volatility__realized_vol_10` | 0.00139 | 0.0200 |
| 16 | `volatility__bb_width_50` | 0.00137 | 0.0524 |
| 17 | `trend__dmn_14` | 0.00117 | 0.0502 |
| 18 | `multi_timeframe__4h_ema_cross` | 0.00064 | 0.0136 |
| 19 | `sequence_patterns__hh_count_20` | 0.00041 | 0.0159 |
| 20 | `time__is_friday` | 0.00035 | 0.0183 |
| 21 | `sequence_patterns__outside_bar_density_20` | 0.00025 | 0.0308 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_100` | 7.99 ⚠️ |
| `volatility__gk_vol_30` | 7.59 ⚠️ |
| `trend__dmn_14` | 5.05 ⚠️ |
| `volatility__realized_vol_60` | 4.75 ✅ |
| `momentum__roc_20` | 4.33 ✅ |
| `swing_position__swing_pos_48` | 4.21 ✅ |
| `volatility__bb_width_50` | 3.80 ✅ |
| `regime__trend_strength_50` | 3.74 ✅ |
| `volatility__realized_vol_10` | 3.40 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.33 ✅ |
| `momentum__roc_10` | 2.91 ✅ |
| `swing_position__dist_to_high_120` | 2.46 ✅ |
| `sequence_patterns__hh_count_20` | 2.33 ✅ |
| `multi_timeframe__4h_ema_cross` | 1.65 ✅ |
| `time__dow_cos` | 1.63 ✅ |
| `returns__ret_lag_1` | 1.61 ✅ |
| `time__is_friday` | 1.55 ✅ |
| `time__month_sin` | 1.55 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.43 ✅ |
| `microstructure__body_ratio` | 1.17 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01450, top_mi=0.1507, max_vif=7.99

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

![joint_returns_ret_lag_1](plots/joint_returns_ret_lag_1.png)

![joint_volatility_gk_vol_30](plots/joint_volatility_gk_vol_30.png)
