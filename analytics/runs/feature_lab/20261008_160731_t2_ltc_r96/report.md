# Feature Lab: t2_ltc_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w2` | 0.00915 | 0.0082 |
| 2 | `ma_cross_context__adx_14` | 0.00744 | 0.0230 |
| 3 | `ma_cross_context__cusum_flips_96` | 0.00666 | 0.0128 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00484 | 0.0095 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00373 | 0.0037 |
| 6 | `ma_geometry__dist` | 0.00357 | 0.0000 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00200 | 0.0202 |
| 8 | `ma_geometry__slope_short_streak` | 0.00199 | 0.0179 |
| 9 | `ma_geometry__n_cross_50` | 0.00185 | 0.0228 |
| 10 | `ma_geometry__lower_wick` | 0.00170 | 0.0210 |
| 11 | `ma_geometry__n_cross_100` | 0.00168 | 0.0100 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00118 | 0.0457 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00067 | 0.0369 |
| 14 | `ma_geometry__dist_z_50` | 0.00063 | 0.0464 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 7.74 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.38 ✅ |
| `ma_geometry__dist_z_50` | 3.90 ✅ |
| `ma_cross_context__pos_in_w2` | 3.48 ✅ |
| `ma_geometry__dist` | 3.47 ✅ |
| `ma_geometry__slope_short_streak` | 2.34 ✅ |
| `ma_geometry__n_cross_50` | 1.94 ✅ |
| `ma_cross_context__cusum_net_s` | 1.86 ✅ |
| `ma_geometry__n_cross_100` | 1.70 ✅ |
| `ma_cross_context__dist_low_w1` | 1.60 ✅ |
| `ma_cross_context__adx_14` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00915, top_mi=0.0464, max_vif=7.74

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

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)
