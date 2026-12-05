# Feature Lab: pp_hbar_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.02395 | 0.0443 |
| 2 | `ma_cross_context__adx_28` | 0.02084 | 0.0310 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01731 | 0.0439 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.01384 | 0.0266 |
| 5 | `ma_cross_context__pos_in_m1` | 0.01051 | 0.1015 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00981 | 0.0751 |
| 7 | `ma_geometry__body` | 0.00661 | 0.0003 |
| 8 | `ma_geometry__dist_max_20` | 0.00493 | 0.0000 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00332 | 0.0009 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00301 | 0.0527 |
| 11 | `ma_geometry__dist_z_50` | 0.00222 | 0.0763 |
| 12 | `ma_geometry__dist_lag1` | 0.00080 | 0.0194 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00078 | 0.0240 |
| 14 | `ma_geometry__upper_wick` | 0.00075 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 3.49 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.35 ✅ |
| `ma_geometry__dist_z_50` | 2.97 ✅ |
| `ma_geometry__dist_lag1` | 2.86 ✅ |
| `ma_cross_context__cusum_net_f` | 2.82 ✅ |
| `ma_geometry__dist_max_20` | 2.78 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 2.53 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.27 ✅ |
| `ma_geometry__upper_wick` | 1.89 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.61 ✅ |
| `ma_cross_context__pos_in_m1` | 1.61 ✅ |
| `ma_cross_context__adx_28` | 1.45 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.31 ✅ |
| `ma_cross_context__adx_change_1` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02395, top_mi=0.1015, max_vif=3.49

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
