# Feature Lab: t2_sol_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__ribbon_width` | 0.01630 | 0.0514 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00984 | 0.0321 |
| 3 | `ma_geometry__upper_wick` | 0.00936 | 0.0212 |
| 4 | `ma_geometry__lower_wick` | 0.00742 | 0.0034 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00696 | 0.0227 |
| 6 | `ma_cross_context__di_minus` | 0.00664 | 0.0211 |
| 7 | `ma_geometry__body_to_range` | 0.00633 | 0.0061 |
| 8 | `ma_geometry__dist_z_50` | 0.00627 | 0.0439 |
| 9 | `ma_geometry__dist_min_20` | 0.00457 | 0.0352 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00450 | 0.0768 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00425 | 0.0170 |
| 12 | `ma_cross_context__cusum_bars_since_f` | 0.00342 | 0.0197 |
| 13 | `ma_geometry__n_cross_100` | 0.00047 | 0.0000 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00042 | 0.0272 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 3.67 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.34 ✅ |
| `ma_cross_context__di_minus` | 2.91 ✅ |
| `ma_cross_context__pos_in_m1` | 2.62 ✅ |
| `ma_geometry__dist_min_20` | 2.38 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.22 ✅ |
| `ma_geometry__lower_wick` | 1.60 ✅ |
| `ma_geometry__body_to_range` | 1.57 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.46 ✅ |
| `ma_geometry__n_cross_100` | 1.43 ✅ |
| `ma_cross_context__cusum_net_s` | 1.41 ✅ |
| `ma_geometry__upper_wick` | 1.31 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.29 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01630, top_mi=0.0768, max_vif=3.67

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

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
