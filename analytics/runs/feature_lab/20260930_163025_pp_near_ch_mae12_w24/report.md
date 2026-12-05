# Feature Lab: pp_near_ch_mae12_w24

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01446 | 0.0412 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01332 | 0.0000 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01201 | 0.0055 |
| 4 | `ma_geometry__dist_z_50` | 0.01004 | 0.0059 |
| 5 | `ma_cross_context__squeeze_age` | 0.00670 | 0.0208 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00651 | 0.0100 |
| 7 | `ma_cross_context__di_plus` | 0.00608 | 0.0664 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00578 | 0.0101 |
| 9 | `ma_cross_context__range_w1` | 0.00511 | 0.0142 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00437 | 0.0305 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00373 | 0.0587 |
| 12 | `ma_cross_context__bb_width_20` | 0.00369 | 0.0208 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00368 | 0.0082 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00326 | 0.0047 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 3.61 ✅ |
| `ma_geometry_ext__mid_vs_long` | 3.22 ✅ |
| `ma_cross_context__pos_in_m1` | 2.99 ✅ |
| `ma_cross_context__di_plus` | 2.93 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.69 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.48 ✅ |
| `ma_cross_context__dist_low_w2` | 2.05 ✅ |
| `ma_cross_context__range_w1` | 1.66 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.51 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.48 ✅ |
| `ma_cross_context__squeeze_age` | 1.33 ✅ |
| `ma_cross_context__bb_width_20` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01446, top_mi=0.0664, max_vif=3.61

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
