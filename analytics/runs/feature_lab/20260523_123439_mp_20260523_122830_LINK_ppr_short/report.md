# Feature Lab: mp_20260523_122830_LINK_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.01371 | 0.0812 |
| 2 | `swing_position__dist_to_high_8` | 0.01155 | 0.0239 |
| 3 | `volatility__bb_width_50` | 0.01039 | 0.0351 |
| 4 | `returns__ret_lag_1` | 0.01034 | 0.0360 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00952 | 0.0304 |
| 6 | `swing_position__swing_pos_48` | 0.00608 | 0.0146 |
| 7 | `microstructure__gap_filled` | 0.00497 | 0.0631 |
| 8 | `returns__logret_lag_3` | 0.00283 | 0.0357 |
| 9 | `time__is_friday` | 0.00273 | 0.0405 |
| 10 | `momentum__stoch_d_21` | 0.00273 | 0.0319 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00246 | 0.0445 |
| 12 | `volatility__gk_vol_30` | 0.00224 | 0.0149 |
| 13 | `time__is_europe` | 0.00182 | 0.0438 |
| 14 | `time__month_sin` | 0.00006 | 0.0848 |
| 15 | `sequence_patterns__is_wr7` | 0.00001 | 0.0241 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__gk_vol_30` | 6.28 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 4.54 ✅ |
| `momentum__stoch_d_21` | 4.37 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.88 ✅ |
| `momentum__roc_20` | 3.12 ✅ |
| `swing_position__swing_pos_48` | 2.92 ✅ |
| `volatility__bb_width_50` | 2.23 ✅ |
| `swing_position__dist_to_high_8` | 1.80 ✅ |
| `returns__ret_lag_1` | 1.42 ✅ |
| `time__month_sin` | 1.22 ✅ |
| `returns__logret_lag_3` | 1.19 ✅ |
| `time__is_europe` | 1.14 ✅ |
| `sequence_patterns__is_wr7` | 1.09 ✅ |
| `microstructure__gap_filled` | 1.08 ✅ |
| `time__is_friday` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.01371, top_mi=0.0848, max_vif=6.28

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

![joint_swing_position_dist_to_high_8](plots/joint_swing_position_dist_to_high_8.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
