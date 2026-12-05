# Feature Lab: zec5_e520_slf_h6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02617 | 0.0165 |
| 2 | `ma_cross_context__di_ratio` | 0.01192 | 0.0137 |
| 3 | `ma_geometry_ext__atr_vs_dist` | 0.01182 | 0.0161 |
| 4 | `ma_geometry__approach_gap` | 0.01121 | 0.0031 |
| 5 | `ma_geometry__lower_wick` | 0.01046 | 0.0000 |
| 6 | `ma_geometry_ext__xlong_slope_20` | 0.00969 | 0.0000 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00962 | 0.0046 |
| 8 | `ma_geometry__efficiency_20` | 0.00911 | 0.0164 |
| 9 | `ma_geometry__upper_wick` | 0.00795 | 0.0000 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00780 | 0.0354 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00664 | 0.0161 |
| 12 | `ma_geometry__dist_lag5` | 0.00554 | 0.0000 |
| 13 | `ma_geometry__dist_std_20` | 0.00539 | 0.0088 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00535 | 0.0013 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 2.78 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.67 ✅ |
| `ma_cross_context__di_ratio` | 2.39 ✅ |
| `ma_geometry__dist_lag5` | 2.34 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.61 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.47 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.36 ✅ |
| `ma_cross_context__vol_x_adx` | 1.31 ✅ |
| `ma_geometry__approach_gap` | 1.30 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.29 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry__dist_std_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02617, top_mi=0.0354, max_vif=2.78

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_atr_vs_dist](plots/joint_ma_geometry_ext_atr_vs_dist.png)
