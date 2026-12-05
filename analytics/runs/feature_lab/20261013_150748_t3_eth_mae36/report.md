# Feature Lab: t3_eth_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__dist_lag5` | 0.02798 | 0.0000 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01845 | 0.0147 |
| 3 | `ma_cross_context__cusum_fill_neg_f` | 0.01008 | 0.0086 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00764 | 0.0226 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00741 | 0.0364 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00637 | 0.0227 |
| 7 | `ma_geometry__dist_z_50` | 0.00570 | 0.0000 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00506 | 0.0450 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00429 | 0.0145 |
| 10 | `ma_geometry__slope_long_5` | 0.00357 | 0.0000 |
| 11 | `ma_geometry__dist_std_20` | 0.00332 | 0.0000 |
| 12 | `ma_cross_context__bb_width_20` | 0.00296 | 0.0331 |
| 13 | `ma_cross_context__squeeze_age` | 0.00228 | 0.0119 |
| 14 | `ma_cross_context__di_minus` | 0.00222 | 0.0145 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 2.34 ✅ |
| `ma_geometry__dist_lag5` | 1.91 ✅ |
| `ma_cross_context__di_minus` | 1.85 ✅ |
| `ma_geometry__slope_long_5` | 1.64 ✅ |
| `ma_cross_context__vol_x_adx` | 1.58 ✅ |
| `ma_cross_context__bb_width_20` | 1.57 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.55 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.41 ✅ |
| `ma_geometry__dist_std_20` | 1.40 ✅ |
| `ma_cross_context__squeeze_age` | 1.32 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.29 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.17 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.09 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02798, top_mi=0.0450, max_vif=2.34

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
