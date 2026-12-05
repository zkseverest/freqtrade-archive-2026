# Feature Lab: t4_sui_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.04376 | 0.0902 |
| 2 | `ma_cross_context__rvol_20` | 0.04123 | 0.0241 |
| 3 | `ma_cross_context__cusum_last_sign_s` | 0.00647 | 0.0329 |
| 4 | `ma_cross_context__pos_in_w1` | 0.00640 | 0.0721 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00459 | 0.0320 |
| 6 | `ma_geometry__n_cross_100` | 0.00380 | 0.0410 |
| 7 | `ma_geometry__dist_z_50` | 0.00358 | 0.0179 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00313 | 0.0125 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00286 | 0.0134 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00223 | 0.0271 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00198 | 0.0402 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00079 | 0.0074 |
| 13 | `ma_cross_context__expansion_age` | 0.00043 | 0.0217 |
| 14 | `ma_geometry__efficiency_20` | 0.00043 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.54 ⚠️ |
| `ma_geometry__dist_z_50` | 6.42 ⚠️ |
| `ma_cross_context__rvol_20` | 5.48 ⚠️ |
| `ma_cross_context__pos_in_w1` | 4.61 ✅ |
| `ma_cross_context__pos_in_w2` | 3.48 ✅ |
| `ma_cross_context__dist_high_w2` | 2.78 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.71 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.97 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.82 ✅ |
| `ma_geometry__efficiency_20` | 1.37 ✅ |
| `ma_cross_context__expansion_age` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.21 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.20 ✅ |
| `ma_geometry__n_cross_100` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04376, top_mi=0.0902, max_vif=7.54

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_cusum_last_sign_s](plots/joint_ma_cross_context_cusum_last_sign_s.png)

![joint_ma_cross_context_rvol_20](plots/joint_ma_cross_context_rvol_20.png)
