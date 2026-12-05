# Feature Lab: t4_op_rp48

**Target:** `ma_cross_path` {'horizon': 48, 'mode': 'regime_persist', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_minus` | 0.03795 | 0.0720 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.01700 | 0.0652 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.00615 | 0.0542 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00570 | 0.0847 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00480 | 0.0208 |
| 6 | `ma_cross_context__pos_in_w1` | 0.00425 | 0.0285 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00401 | 0.0109 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00348 | 0.0075 |
| 9 | `ma_geometry__dist_max_20` | 0.00344 | 0.0042 |
| 10 | `ma_geometry__dist_lag1` | 0.00246 | 0.0109 |
| 11 | `ma_cross_context__adx_14` | 0.00228 | 0.0438 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00187 | 0.0318 |
| 13 | `ma_geometry_ext__short_vs_mid` | 0.00132 | 0.0162 |
| 14 | `ma_geometry__approach_gap` | 0.00100 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 7.97 ⚠️ |
| `ma_cross_context__pos_in_w1` | 5.52 ⚠️ |
| `ma_geometry__dist_max_20` | 5.35 ⚠️ |
| `ma_cross_context__dist_high_w1` | 3.62 ✅ |
| `ma_cross_context__di_minus` | 3.00 ✅ |
| `ma_geometry__dist_lag1` | 2.75 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.11 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.11 ✅ |
| `ma_cross_context__adx_14` | 1.93 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.88 ✅ |
| `ma_cross_context__adx_slope_5` | 1.41 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.32 ✅ |
| `ma_geometry__approach_gap` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03795, top_mi=0.0847, max_vif=7.97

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
