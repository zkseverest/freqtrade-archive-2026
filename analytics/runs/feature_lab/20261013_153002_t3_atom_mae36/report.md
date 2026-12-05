# Feature Lab: t3_atom_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02070 | 0.0000 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01735 | 0.0164 |
| 3 | `ma_cross_context__adx_14` | 0.00904 | 0.0451 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00830 | 0.1109 |
| 5 | `ma_geometry__efficiency_20` | 0.00817 | 0.0510 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00653 | 0.0364 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00640 | 0.0171 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00615 | 0.0000 |
| 9 | `ma_geometry__dist` | 0.00581 | 0.0512 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00409 | 0.0103 |
| 11 | `ma_cross_context__cusum_dir_agree` | 0.00390 | 0.0063 |
| 12 | `ma_geometry__dist_z_50` | 0.00285 | 0.0000 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00214 | 0.0415 |
| 14 | `ma_geometry__approach_gap` | 0.00176 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.22 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.90 ✅ |
| `ma_cross_context__dist_low_w1` | 1.64 ✅ |
| `ma_geometry__dist_z_50` | 1.46 ✅ |
| `ma_cross_context__adx_14` | 1.46 ✅ |
| `ma_cross_context__cusum_net_s` | 1.44 ✅ |
| `ma_cross_context__dist_high_w1` | 1.40 ✅ |
| `ma_cross_context__adx_slope_5` | 1.40 ✅ |
| `ma_cross_context__parkinson_20` | 1.37 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.34 ✅ |
| `ma_geometry__approach_gap` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.30 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02070, top_mi=0.1109, max_vif=2.22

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
