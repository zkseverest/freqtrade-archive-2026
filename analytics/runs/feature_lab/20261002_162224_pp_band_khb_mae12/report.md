# Feature Lab: pp_band_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02764 | 0.0717 |
| 2 | `ma_geometry__efficiency_20` | 0.02433 | 0.0000 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01693 | 0.0968 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.01218 | 0.0685 |
| 5 | `ma_cross_context__cusum_bars_since_f` | 0.01057 | 0.0459 |
| 6 | `ma_cross_context__cusum_fill_neg_f` | 0.00875 | 0.0258 |
| 7 | `ma_cross_context__natr_14` | 0.00776 | 0.0836 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00757 | 0.0000 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00529 | 0.0647 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00436 | 0.0600 |
| 11 | `ma_geometry__dist_z_50` | 0.00430 | 0.0156 |
| 12 | `ma_geometry__dist_min_20` | 0.00380 | 0.0793 |
| 13 | `ma_cross_context__squeeze_age` | 0.00374 | 0.0000 |
| 14 | `ma_geometry__body_to_range` | 0.00296 | 0.0169 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.60 ✅ |
| `ma_geometry__dist_min_20` | 3.46 ✅ |
| `ma_geometry__dist_z_50` | 3.44 ✅ |
| `ma_cross_context__dist_high_w1` | 2.72 ✅ |
| `ma_cross_context__vol_x_adx` | 2.18 ✅ |
| `ma_geometry__efficiency_20` | 1.99 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.75 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.72 ✅ |
| `ma_cross_context__dist_low_m1` | 1.59 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.47 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.40 ✅ |
| `ma_cross_context__squeeze_age` | 1.31 ✅ |
| `ma_cross_context__natr_14` | 1.28 ✅ |
| `ma_geometry__body_to_range` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02764, top_mi=0.0968, max_vif=3.60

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
