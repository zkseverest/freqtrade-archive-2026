# Feature Lab: t3_xlm_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02368 | 0.0308 |
| 2 | `ma_geometry_ext__xlong_slope_20` | 0.02156 | 0.0148 |
| 3 | `ma_cross_context__cusum_net_s` | 0.01183 | 0.0359 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01183 | 0.0918 |
| 5 | `ma_geometry__body_to_range` | 0.01096 | 0.0187 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00680 | 0.0252 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00557 | 0.0088 |
| 8 | `ma_geometry__n_cross_100` | 0.00456 | 0.0019 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00364 | 0.0268 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00335 | 0.0188 |
| 11 | `ma_cross_context__adx_28` | 0.00295 | 0.0418 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00238 | 0.0158 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00213 | 0.0935 |
| 14 | `ma_cross_context__adx_14` | 0.00151 | 0.0106 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 6.59 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.16 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.79 ✅ |
| `ma_cross_context__adx_28` | 2.54 ✅ |
| `ma_cross_context__vol_rank_200` | 2.46 ✅ |
| `ma_cross_context__dist_low_w2` | 1.40 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.37 ✅ |
| `ma_cross_context__cusum_net_s` | 1.34 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.28 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.26 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02368, top_mi=0.0935, max_vif=6.59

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
