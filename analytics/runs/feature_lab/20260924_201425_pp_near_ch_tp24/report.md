# Feature Lab: pp_near_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_max_20` | 0.02727 | 0.0178 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.02059 | 0.0062 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01823 | 0.0010 |
| 4 | `ma_cross_context__di_ratio` | 0.01529 | 0.0070 |
| 5 | `ma_cross_context__adx_change_1` | 0.01335 | 0.0029 |
| 6 | `ma_cross_context__cusum_net_s` | 0.01317 | 0.0151 |
| 7 | `ma_geometry__dist_pct` | 0.01135 | 0.0166 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00870 | 0.0106 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00715 | 0.0033 |
| 10 | `ma_cross_context__adx_14` | 0.00706 | 0.0005 |
| 11 | `ma_geometry__dist_min_20` | 0.00645 | 0.0043 |
| 12 | `ma_geometry__prev_state_len` | 0.00601 | 0.0152 |
| 13 | `ma_geometry__bar_range` | 0.00557 | 0.0213 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 2.76 ✅ |
| `ma_cross_context__adx_slope_5` | 2.57 ✅ |
| `ma_cross_context__adx_change_1` | 2.55 ✅ |
| `ma_geometry__dist_min_20` | 2.52 ✅ |
| `ma_geometry__dist_pct` | 2.25 ✅ |
| `ma_geometry__dist_max_20` | 2.15 ✅ |
| `ma_cross_context__adx_14` | 1.79 ✅ |
| `ma_cross_context__cusum_net_s` | 1.73 ✅ |
| `ma_geometry__bar_range` | 1.60 ✅ |
| `ma_geometry__prev_state_len` | 1.44 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.24 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02727, top_mi=0.0213, max_vif=2.76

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
