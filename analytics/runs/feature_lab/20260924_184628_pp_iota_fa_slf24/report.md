# Feature Lab: pp_iota_fa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01228 | 0.0203 |
| 2 | `ma_cross_context__cusum_net_s` | 0.00708 | 0.0017 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00674 | 0.0013 |
| 4 | `ma_cross_context__parkinson_20` | 0.00566 | 0.0167 |
| 5 | `ma_geometry__upper_wick` | 0.00401 | 0.0046 |
| 6 | `ma_geometry__n_cross_100` | 0.00363 | 0.0000 |
| 7 | `ma_geometry__efficiency_20` | 0.00361 | 0.0000 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00308 | 0.0174 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00286 | 0.0006 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00249 | 0.0086 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00239 | 0.0050 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00227 | 0.0029 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00188 | 0.0106 |
| 14 | `ma_cross_context__squeeze_age` | 0.00126 | 0.0037 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 1.96 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.48 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_cross_context__cusum_net_s` | 1.23 ✅ |
| `ma_cross_context__dist_low_w2` | 1.20 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.20 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |
| `ma_geometry__upper_wick` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01228, top_mi=0.0203, max_vif=1.96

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)
