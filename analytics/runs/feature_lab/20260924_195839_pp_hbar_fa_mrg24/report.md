# Feature Lab: pp_hbar_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_max_20` | 0.01315 | 0.0000 |
| 2 | `ma_geometry__dist_z_50` | 0.01096 | 0.0566 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01000 | 0.0035 |
| 4 | `ma_geometry__slope_short_streak` | 0.00401 | 0.0432 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00387 | 0.0193 |
| 6 | `ma_cross_context__di_minus` | 0.00354 | 0.0414 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00325 | 0.0104 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00307 | 0.0179 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00278 | 0.0054 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00263 | 0.0149 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00249 | 0.0414 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00240 | 0.0133 |
| 13 | `ma_cross_context__cusum_dir_agree` | 0.00238 | 0.0234 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00224 | 0.0039 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 4.96 ✅ |
| `ma_cross_context__dist_low_m1` | 4.68 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.25 ✅ |
| `ma_cross_context__dist_low_w1` | 2.19 ✅ |
| `ma_geometry__dist_max_20` | 2.01 ✅ |
| `ma_geometry__dist_z_50` | 1.87 ✅ |
| `ma_cross_context__vol_rank_200` | 1.58 ✅ |
| `ma_cross_context__di_minus` | 1.45 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.39 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.35 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.22 ✅ |
| `ma_geometry__slope_short_streak` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01315, top_mi=0.0566, max_vif=4.96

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
