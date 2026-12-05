# Feature Lab: fn_SUSHI_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.04518 | 0.0387 |
| 2 | `ma_geometry__dist_std_20` | 0.01042 | 0.0583 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01001 | 0.0018 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00992 | 0.0733 |
| 5 | `ma_cross_context__adx_28` | 0.00924 | 0.0155 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00906 | 0.0314 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00895 | 0.0001 |
| 8 | `ma_geometry_ext__slope_rank_short_100` | 0.00652 | 0.0584 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00527 | 0.0020 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00481 | 0.0280 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00449 | 0.0321 |
| 12 | `ma_geometry_ext__short_vs_mid` | 0.00402 | 0.0447 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00380 | 0.0189 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 7.54 ⚠️ |
| `ma_geometry_ext__short_vs_mid` | 5.68 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 5.21 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.16 ⚠️ |
| `ma_cross_context__dist_high_w2` | 2.93 ✅ |
| `ma_cross_context__adx_28` | 1.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.57 ✅ |
| `ma_cross_context__vol_x_adx` | 1.56 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.43 ✅ |
| `ma_geometry__dist_std_20` | 1.24 ✅ |
| `ma_cross_context__natr_14` | 1.22 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.04518, top_mi=0.0733, max_vif=7.54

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
