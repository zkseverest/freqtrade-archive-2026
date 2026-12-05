# Feature Lab: t2_dash_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01532 | 0.1437 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.00949 | 0.0134 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00725 | 0.0144 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00552 | 0.0884 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00501 | 0.0669 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00495 | 0.0005 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00456 | 0.0001 |
| 8 | `ma_geometry__efficiency_20` | 0.00353 | 0.0060 |
| 9 | `ma_geometry__bar_range` | 0.00238 | 0.0137 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00198 | 0.0173 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00194 | 0.0078 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00193 | 0.0142 |
| 13 | `ma_cross_context__bb_width_20` | 0.00179 | 0.1741 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00173 | 0.0247 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.74 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.02 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.86 ✅ |
| `ma_cross_context__vol_rank_200` | 3.63 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.80 ✅ |
| `ma_cross_context__dist_low_w1` | 1.80 ✅ |
| `ma_cross_context__dist_high_w1` | 1.75 ✅ |
| `ma_cross_context__bb_width_20` | 1.70 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.53 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.52 ✅ |
| `ma_cross_context__adx_slope_5` | 1.34 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.21 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__bar_range` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01532, top_mi=0.1741, max_vif=6.74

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
