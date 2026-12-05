# Feature Lab: exdT1_is

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **204**
- After quality filter: **203**
- After correlation prune: **143**
- After MI top-N: **30**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.20434 | 0.2803 |
| 2 | `swing_position__dist_to_low_240` | 0.08488 | 0.1284 |
| 3 | `volatility__vol_percentile_200` | 0.05944 | 0.2257 |
| 4 | `volatility__bb_width_50` | 0.03348 | 0.1657 |
| 5 | `multi_timeframe__1d_atr_pct` | 0.03263 | 0.2222 |
| 6 | `swing_position__dist_to_low_120` | 0.01912 | 0.0943 |
| 7 | `momentum__cci_28` | 0.01882 | 0.1343 |
| 8 | `volume__obv_change_50` | 0.01382 | 0.0970 |
| 9 | `returns__cum_ret_50` | 0.00982 | 0.0839 |
| 10 | `time__dow_sin` | 0.00787 | 0.1255 |
| 11 | `volatility__realized_vol_60` | 0.00415 | 0.2151 |
| 12 | `levels__dist_pml` | 0.00233 | 0.1523 |
| 13 | `multi_timeframe__4h_atr_pct` | 0.00176 | 0.2103 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 9.43 ⚠️ |
| `volatility__realized_vol_60` | 6.29 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.75 ⚠️ |
| `levels__dist_pml` | 2.77 ✅ |
| `volatility__bb_width_50` | 2.63 ✅ |
| `swing_position__dist_to_low_120` | 2.58 ✅ |
| `swing_position__dist_to_low_240` | 2.29 ✅ |
| `volatility__vol_percentile_200` | 2.19 ✅ |
| `returns__cum_ret_50` | 2.09 ✅ |
| `time__dow_sin` | 2.08 ✅ |
| `time__hours_to_friday_8utc` | 1.97 ✅ |
| `momentum__cci_28` | 1.67 ✅ |
| `volume__obv_change_50` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.20434, top_mi=0.2803, max_vif=9.43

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

![joint_swing_position_dist_to_low_240](plots/joint_swing_position_dist_to_low_240.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_vol_percentile_200](plots/joint_volatility_vol_percentile_200.png)
