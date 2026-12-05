# Feature Lab: pp_bch_fa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_m1` | 0.00314 | 0.0188 |
| 2 | `ma_geometry_ext__dist_curv_10` | 0.00307 | 0.0115 |
| 3 | `ma_geometry__dist_std_20` | 0.00274 | 0.0000 |
| 4 | `ma_cross_context__cusum_flips_96` | 0.00238 | 0.0152 |
| 5 | `ma_geometry__dist_lag3` | 0.00187 | 0.0029 |
| 6 | `ma_geometry_ext__dist_reg_slope_10` | 0.00161 | 0.0213 |
| 7 | `ma_geometry__dist_z_50` | 0.00158 | 0.0148 |
| 8 | `ma_geometry_ext__mid_vs_long` | 0.00155 | 0.0078 |
| 9 | `ma_cross_context__parkinson_20` | 0.00073 | 0.0144 |
| 10 | `ma_cross_context__di_agree_dir` | 0.00059 | 0.0179 |
| 11 | `ma_cross_context__expansion_age` | 0.00031 | 0.0070 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00025 | 0.0128 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00024 | 0.0026 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00016 | 0.0019 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 9.56 ⚠️ |
| `ma_geometry_ext__mid_vs_long` | 6.66 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 3.03 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.63 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.50 ✅ |
| `ma_geometry__dist_z_50` | 2.25 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.52 ✅ |
| `ma_cross_context__parkinson_20` | 1.47 ✅ |
| `ma_cross_context__expansion_age` | 1.43 ✅ |
| `ma_cross_context__dist_high_m1` | 1.43 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.12 ✅ |
| `ma_geometry__dist_std_20` | 1.10 ✅ |
| `ma_cross_context__di_agree_dir` | 1.05 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.03 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.00314, top_mi=0.0213, max_vif=9.56

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
