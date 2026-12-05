# Feature Lab: pp_near_ch_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.02561 | 0.0204 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.02289 | 0.0319 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01329 | 0.0119 |
| 4 | `ma_cross_context__adx_change_1` | 0.01127 | 0.0239 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.01081 | 0.0439 |
| 6 | `ma_geometry_ext__px_vs_mid` | 0.00961 | 0.0528 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00784 | 0.0082 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00741 | 0.0120 |
| 9 | `ma_geometry__body_to_range` | 0.00593 | 0.0109 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00589 | 0.0420 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00539 | 0.0140 |
| 12 | `ma_geometry__dist_z_50` | 0.00522 | 0.0450 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00471 | 0.0515 |
| 14 | `ma_geometry__bar_range` | 0.00433 | 0.0150 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.97 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 7.26 ⚠️ |
| `ma_geometry__dist_z_50` | 2.59 ✅ |
| `ma_cross_context__adx_change_1` | 2.28 ✅ |
| `ma_cross_context__adx_slope_5` | 2.17 ✅ |
| `ma_cross_context__cusum_net_s` | 2.01 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.90 ✅ |
| `ma_cross_context__dist_low_w2` | 1.87 ✅ |
| `ma_geometry__bar_range` | 1.74 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.52 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.35 ✅ |
| `ma_cross_context__vol_x_adx` | 1.25 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02561, top_mi=0.0528, max_vif=7.97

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
