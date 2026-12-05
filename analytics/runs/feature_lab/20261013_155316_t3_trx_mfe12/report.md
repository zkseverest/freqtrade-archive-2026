# Feature Lab: t3_trx_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__px_vs_mid` | 0.03171 | 0.0183 |
| 2 | `ma_geometry__dist` | 0.01728 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01006 | 0.0133 |
| 4 | `ma_geometry__dist_acc` | 0.00852 | 0.0000 |
| 5 | `ma_geometry_ext__ma_long_env_pos` | 0.00699 | 0.0667 |
| 6 | `ma_cross_context__di_minus` | 0.00650 | 0.0070 |
| 7 | `ma_cross_context__adx_change_1` | 0.00634 | 0.0395 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00451 | 0.0173 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00448 | 0.0160 |
| 10 | `ma_geometry__slope_short_10` | 0.00447 | 0.0002 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00442 | 0.0132 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00436 | 0.0121 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00424 | 0.0183 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00415 | 0.0160 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 8.44 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 6.88 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 6.19 ⚠️ |
| `ma_cross_context__pos_in_w1` | 5.43 ⚠️ |
| `ma_geometry__dist` | 4.17 ✅ |
| `ma_cross_context__di_minus` | 2.91 ✅ |
| `ma_geometry__dist_acc` | 1.95 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.66 ✅ |
| `ma_geometry__slope_short_10` | 1.66 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.49 ✅ |
| `ma_cross_context__vol_rank_200` | 1.39 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.34 ✅ |
| `ma_cross_context__adx_change_1` | 1.32 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03171, top_mi=0.0667, max_vif=8.44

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
