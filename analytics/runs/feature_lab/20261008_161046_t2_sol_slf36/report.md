# Feature Lab: t2_sol_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_geometry__slope_long_r2_20` | 0.01130 | 0.0233 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01113 | 0.0016 |
| 3 | `ma_geometry__bar_range` | 0.00420 | 0.0000 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00416 | 0.0267 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00405 | 0.0015 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.00373 | 0.0146 |
| 7 | `ma_geometry__body_to_range` | 0.00336 | 0.0000 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00243 | 0.0218 |
| 9 | `ma_geometry__dist_std_20` | 0.00198 | 0.0000 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00185 | 0.0042 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00146 | 0.0000 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00112 | 0.0529 |
| 13 | `ma_cross_context__cusum_dir_agree` | 0.00061 | 0.0177 |
| 14 | `ma_cross_context__parkinson_20` | 0.00044 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.12 ⚠️ |
| `ma_cross_context__dist_high_w1` | 3.51 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.32 ✅ |
| `ma_cross_context__vol_x_adx` | 1.53 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.47 ✅ |
| `ma_geometry__dist_std_20` | 1.39 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.32 ✅ |
| `ma_geometry__bar_range` | 1.29 ✅ |
| `ma_cross_context__parkinson_20` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01130, top_mi=0.0529, max_vif=5.12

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
