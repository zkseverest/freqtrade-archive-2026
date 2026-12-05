# Feature Lab: pp_dot_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **85**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.03328 | 0.0663 |
| 2 | `ma_geometry__dist_max_20` | 0.01190 | 0.0259 |
| 3 | `ma_cross_context__cusum_bars_since_f` | 0.00906 | 0.0227 |
| 4 | `ma_cross_context__cusum_net_s` | 0.00835 | 0.1050 |
| 5 | `ma_cross_context__parkinson_20` | 0.00622 | 0.0855 |
| 6 | `ma_geometry__dist_lag1` | 0.00527 | 0.0915 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00488 | 0.0099 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00482 | 0.0118 |
| 9 | `ma_geometry__dist_z_50` | 0.00437 | 0.0816 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00432 | 0.0000 |
| 11 | `ma_geometry_ext__dist_reg_slope_10` | 0.00334 | 0.0215 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00296 | 0.0270 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00215 | 0.0250 |
| 14 | `ma_geometry_ext__atr_vs_dist` | 0.00161 | 0.0182 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_reg_slope_10` | 7.58 ⚠️ |
| `ma_cross_context__dist_low_w1` | 5.44 ⚠️ |
| `ma_geometry__dist_z_50` | 4.18 ✅ |
| `ma_geometry__dist_max_20` | 4.09 ✅ |
| `ma_cross_context__pos_in_w2` | 3.42 ✅ |
| `ma_geometry__dist_lag1` | 3.06 ✅ |
| `ma_cross_context__adx_change_1` | 2.98 ✅ |
| `ma_cross_context__adx_slope_5` | 2.73 ✅ |
| `ma_cross_context__cusum_net_s` | 1.59 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.56 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.54 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03328, top_mi=0.1050, max_vif=7.58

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_cusum_bars_since_f](plots/joint_ma_cross_context_cusum_bars_since_f.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
