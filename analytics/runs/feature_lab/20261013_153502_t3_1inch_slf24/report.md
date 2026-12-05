# Feature Lab: t3_1inch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.02137 | 0.0163 |
| 2 | `ma_cross_context__di_plus` | 0.01142 | 0.0015 |
| 3 | `ma_cross_context__pos_in_m1` | 0.01016 | 0.0181 |
| 4 | `ma_cross_context__bb_width_20` | 0.00979 | 0.0035 |
| 5 | `ma_geometry__approach_gap` | 0.00863 | 0.0258 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00832 | 0.0116 |
| 7 | `ma_cross_context__parkinson_20` | 0.00674 | 0.0333 |
| 8 | `ma_geometry__slope_short_streak` | 0.00567 | 0.0034 |
| 9 | `ma_geometry_ext__curv_long_10` | 0.00529 | 0.0043 |
| 10 | `ma_cross_context__di_agree_dir` | 0.00387 | 0.0249 |
| 11 | `ma_geometry__dist_std_20` | 0.00372 | 0.0098 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00368 | 0.0201 |
| 13 | `ma_geometry__dist_lag5` | 0.00313 | 0.0000 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00284 | 0.0215 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.55 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.51 ✅ |
| `ma_geometry__slope_short_streak` | 2.91 ✅ |
| `ma_geometry__dist_lag5` | 2.80 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.68 ✅ |
| `ma_geometry__dist_std_20` | 1.85 ✅ |
| `ma_cross_context__di_plus` | 1.70 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.56 ✅ |
| `ma_cross_context__vol_x_adx` | 1.45 ✅ |
| `ma_cross_context__pos_in_m1` | 1.40 ✅ |
| `ma_cross_context__dist_low_w2` | 1.37 ✅ |
| `ma_geometry__approach_gap` | 1.10 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02137, top_mi=0.0333, max_vif=5.55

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
