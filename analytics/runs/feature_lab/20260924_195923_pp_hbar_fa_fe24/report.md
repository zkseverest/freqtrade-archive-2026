# Feature Lab: pp_hbar_fa_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.01726 | 0.0217 |
| 2 | `ma_cross_context__dist_high_m1` | 0.01207 | 0.0032 |
| 3 | `ma_geometry__dist_z_50` | 0.00969 | 0.0067 |
| 4 | `ma_geometry_ext__dist_reg_r2_10` | 0.00930 | 0.0034 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00843 | 0.0161 |
| 6 | `ma_cross_context__atr_change_10` | 0.00807 | 0.0180 |
| 7 | `ma_cross_context__bb_width_20` | 0.00681 | 0.0330 |
| 8 | `ma_geometry__bar_above_long` | 0.00534 | 0.0061 |
| 9 | `ma_geometry__body` | 0.00249 | 0.0000 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00231 | 0.0063 |
| 11 | `ma_geometry_ext__bars_to_cross_est` | 0.00223 | 0.0304 |
| 12 | `ma_cross_context__adx_14` | 0.00218 | 0.0127 |
| 13 | `ma_geometry__prev_state_len` | 0.00204 | 0.0000 |
| 14 | `ma_geometry__dist_lag5` | 0.00202 | 0.0245 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 2.67 ✅ |
| `ma_geometry__dist_z_50` | 2.51 ✅ |
| `ma_geometry__bar_above_long` | 2.16 ✅ |
| `ma_cross_context__dist_high_m1` | 1.85 ✅ |
| `ma_geometry__dist_lag5` | 1.74 ✅ |
| `ma_cross_context__bb_width_20` | 1.65 ✅ |
| `ma_geometry__body` | 1.54 ✅ |
| `ma_cross_context__atr_change_10` | 1.47 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.39 ✅ |
| `ma_cross_context__adx_14` | 1.38 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.24 ✅ |
| `ma_geometry__prev_state_len` | 1.17 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01726, top_mi=0.0330, max_vif=2.67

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

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
