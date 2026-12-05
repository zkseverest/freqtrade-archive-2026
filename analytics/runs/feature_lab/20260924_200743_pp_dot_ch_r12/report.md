# Feature Lab: pp_dot_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.03065 | 0.0003 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01818 | 0.0585 |
| 3 | `ma_geometry__body` | 0.00745 | 0.0000 |
| 4 | `ma_cross_context__adx_28` | 0.00603 | 0.0666 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00483 | 0.0533 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00481 | 0.0697 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00405 | 0.0174 |
| 8 | `ma_geometry__slope_long_20` | 0.00377 | 0.0000 |
| 9 | `ma_geometry__approach_gap` | 0.00344 | 0.0067 |
| 10 | `ma_geometry__dist` | 0.00297 | 0.0136 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00260 | 0.0382 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00203 | 0.0200 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00195 | 0.0030 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00172 | 0.0568 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 3.20 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.13 ✅ |
| `ma_cross_context__vol_rank_200` | 3.08 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.55 ✅ |
| `ma_cross_context__vol_x_adx` | 2.51 ✅ |
| `ma_cross_context__pos_in_w2` | 2.49 ✅ |
| `ma_geometry__slope_long_20` | 2.49 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.89 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.77 ✅ |
| `ma_cross_context__adx_28` | 1.68 ✅ |
| `ma_geometry__approach_gap` | 1.54 ✅ |
| `ma_cross_context__adx_slope_5` | 1.48 ✅ |
| `ma_geometry__body` | 1.47 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03065, top_mi=0.0697, max_vif=3.20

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
