# Feature Lab: t2_ltc_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01170 | 0.0965 |
| 2 | `ma_geometry__slope_long_3` | 0.01162 | 0.0071 |
| 3 | `ma_cross_context__atr_change_10` | 0.01014 | 0.0003 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00944 | 0.1206 |
| 5 | `ma_geometry__lower_wick` | 0.00709 | 0.0557 |
| 6 | `ma_geometry__prev_state_len` | 0.00614 | 0.0020 |
| 7 | `ma_cross_context__adx_14` | 0.00535 | 0.0279 |
| 8 | `ma_cross_context__bb_width_20` | 0.00533 | 0.0350 |
| 9 | `ma_geometry__slope_long_20` | 0.00467 | 0.0021 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00455 | 0.0193 |
| 11 | `ma_geometry__dist_max_20` | 0.00427 | 0.0365 |
| 12 | `ma_geometry__px_vs_long_pct` | 0.00388 | 0.0404 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00385 | 0.0324 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00374 | 0.0698 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.19 ⚠️ |
| `ma_geometry__dist_max_20` | 4.81 ✅ |
| `ma_geometry__slope_long_3` | 3.34 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.80 ✅ |
| `ma_cross_context__adx_14` | 2.75 ✅ |
| `ma_cross_context__pos_in_w2` | 2.28 ✅ |
| `ma_cross_context__vol_x_adx` | 2.24 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.75 ✅ |
| `ma_cross_context__adx_slope_5` | 1.62 ✅ |
| `ma_cross_context__bb_width_20` | 1.61 ✅ |
| `ma_cross_context__atr_change_10` | 1.60 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.31 ✅ |
| `ma_geometry__lower_wick` | 1.14 ✅ |
| `ma_geometry__prev_state_len` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01170, top_mi=0.1206, max_vif=7.19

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
