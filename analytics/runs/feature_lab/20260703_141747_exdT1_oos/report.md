# Feature Lab: exdT1_oos

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20260101-20260623`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **204**
- After quality filter: **199**
- After correlation prune: **141**
- After MI top-N: **30**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.28717 | 0.3898 |
| 2 | `volatility__realized_vol_30` | 0.07235 | 0.3210 |
| 3 | `volatility__vol_percentile_200` | 0.06375 | 0.2378 |
| 4 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.04667 | 0.3474 |
| 5 | `swing_position__dist_to_high_120` | 0.03161 | 0.1855 |
| 6 | `time__dow_sin` | 0.02569 | 0.2334 |
| 7 | `time__is_sunday` | 0.02345 | 0.1244 |
| 8 | `levels__dist_pwh` | 0.02033 | 0.2020 |
| 9 | `momentum__cci_14` | 0.00897 | 0.1262 |
| 10 | `multi_timeframe__4h_adx` | 0.00707 | 0.2167 |
| 11 | `multi_timeframe__4h_rsi_14` | 0.00396 | 0.2090 |
| 12 | `multi_timeframe__4h_price_vs_ema200` | 0.00245 | 0.2787 |
| 13 | `time__dom_sin` | 0.00151 | 0.2277 |
| 14 | `levels__dist_pmh` | 0.00107 | 0.1825 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_vs_1h_atr_ratio` | 5.45 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 5.37 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 3.42 ✅ |
| `swing_position__dist_to_high_120` | 3.39 ✅ |
| `volatility__realized_vol_30` | 3.28 ✅ |
| `levels__dist_pmh` | 2.78 ✅ |
| `volatility__vol_percentile_200` | 2.73 ✅ |
| `time__dow_sin` | 2.57 ✅ |
| `levels__dist_pwh` | 2.47 ✅ |
| `multi_timeframe__4h_adx` | 2.37 ✅ |
| `momentum__cci_14` | 2.03 ✅ |
| `time__hours_to_friday_8utc` | 1.94 ✅ |
| `time__is_sunday` | 1.49 ✅ |
| `time__dom_sin` | 1.28 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.28717, top_mi=0.3898, max_vif=5.45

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

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)

![joint_volatility_vol_percentile_200](plots/joint_volatility_vol_percentile_200.png)
