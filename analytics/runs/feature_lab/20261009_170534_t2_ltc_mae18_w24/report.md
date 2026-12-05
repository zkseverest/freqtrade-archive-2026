# Feature Lab: t2_ltc_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02547 | 0.0319 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01936 | 0.0557 |
| 3 | `ma_cross_context__bb_width_20` | 0.01328 | 0.0227 |
| 4 | `ma_geometry__upper_wick` | 0.01198 | 0.0607 |
| 5 | `ma_geometry__efficiency_20` | 0.01012 | 0.0766 |
| 6 | `ma_cross_context__cusum_fill_neg_f` | 0.00943 | 0.0067 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00812 | 0.0147 |
| 8 | `ma_cross_context__adx_14` | 0.00610 | 0.0148 |
| 9 | `ma_cross_context__di_minus` | 0.00498 | 0.0109 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00466 | 0.0000 |
| 11 | `ma_cross_context__squeeze_age` | 0.00391 | 0.0156 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00386 | 0.0000 |
| 13 | `ma_geometry_ext__ma_long_env_pos` | 0.00385 | 0.0403 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00348 | 0.0036 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.26 ✅ |
| `ma_cross_context__adx_14` | 2.80 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.69 ✅ |
| `ma_cross_context__di_minus` | 2.67 ✅ |
| `ma_cross_context__vol_x_adx` | 2.55 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.18 ✅ |
| `ma_cross_context__bb_width_20` | 2.00 ✅ |
| `ma_cross_context__dist_low_w2` | 1.61 ✅ |
| `ma_cross_context__squeeze_age` | 1.57 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.30 ✅ |
| `ma_geometry__upper_wick` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.15 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02547, top_mi=0.0766, max_vif=3.26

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
