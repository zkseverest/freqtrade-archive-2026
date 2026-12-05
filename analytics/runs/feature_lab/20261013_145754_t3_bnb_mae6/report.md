# Feature Lab: t3_bnb_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.02664 | 0.0177 |
| 2 | `ma_cross_context__dist_low_m1` | 0.02611 | 0.0316 |
| 3 | `ma_cross_context__vol_rank_200` | 0.02433 | 0.0000 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.02426 | 0.0283 |
| 5 | `ma_geometry__body_to_range` | 0.01907 | 0.0000 |
| 6 | `ma_geometry__bar_range` | 0.01705 | 0.0000 |
| 7 | `ma_geometry__lower_wick` | 0.01504 | 0.0000 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.01104 | 0.0196 |
| 9 | `ma_cross_context__adx_14` | 0.01011 | 0.0460 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00991 | 0.0302 |
| 11 | `ma_geometry__approach_gap` | 0.00981 | 0.0000 |
| 12 | `ma_geometry__dist_std_20` | 0.00812 | 0.0182 |
| 13 | `ma_cross_context__cusum_fill_pos_s` | 0.00807 | 0.0433 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00709 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.97 ✅ |
| `ma_cross_context__vol_rank_200` | 3.05 ✅ |
| `ma_geometry__bar_range` | 3.03 ✅ |
| `ma_geometry__lower_wick` | 2.76 ✅ |
| `ma_geometry__body_to_range` | 1.95 ✅ |
| `ma_cross_context__di_plus` | 1.95 ✅ |
| `ma_cross_context__adx_14` | 1.80 ✅ |
| `ma_geometry__dist_std_20` | 1.76 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.67 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.58 ✅ |
| `ma_geometry__approach_gap` | 1.57 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.56 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.35 ✅ |
| `ma_cross_context__dist_low_m1` | 1.28 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02664, top_mi=0.0460, max_vif=3.97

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
