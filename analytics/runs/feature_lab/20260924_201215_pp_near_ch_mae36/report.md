# Feature Lab: pp_near_ch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01426 | 0.0402 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01274 | 0.0498 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01253 | 0.0012 |
| 4 | `ma_geometry_ext__short_vs_mid` | 0.01162 | 0.0515 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.01096 | 0.0087 |
| 6 | `ma_geometry_ext__slope_rank_short_100` | 0.00815 | 0.0326 |
| 7 | `ma_geometry__close_pos_in_bar` | 0.00808 | 0.0086 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00796 | 0.0482 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00766 | 0.0065 |
| 10 | `ma_cross_context__adx_28` | 0.00749 | 0.0447 |
| 11 | `ma_geometry__prev_state_len` | 0.00717 | 0.0473 |
| 12 | `ma_geometry__dist_max_20` | 0.00586 | 0.0188 |
| 13 | `ma_geometry__bar_range` | 0.00545 | 0.0344 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00486 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 9.75 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 5.43 ⚠️ |
| `ma_geometry__dist_max_20` | 3.75 ✅ |
| `ma_geometry__prev_state_len` | 1.66 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.57 ✅ |
| `ma_cross_context__dist_low_w2` | 1.50 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.48 ✅ |
| `ma_cross_context__adx_28` | 1.47 ✅ |
| `ma_cross_context__vol_rank_200` | 1.46 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.36 ✅ |
| `ma_geometry__bar_range` | 1.29 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.26 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01426, top_mi=0.0515, max_vif=9.75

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
