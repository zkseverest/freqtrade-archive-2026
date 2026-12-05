# Feature Lab: pp_band_ch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.01272 | 0.7328 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01164 | 0.0148 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01073 | 0.1602 |
| 4 | `ma_cross_context__bb_width_20` | 0.00860 | 0.2424 |
| 5 | `ma_cross_context__adx_change_1` | 0.00653 | 0.0198 |
| 6 | `ma_geometry__body` | 0.00366 | 0.0122 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00327 | 0.0166 |
| 8 | `ma_geometry__dist_max_20` | 0.00284 | 0.0176 |
| 9 | `ma_geometry__bar_above_long` | 0.00251 | 0.0118 |
| 10 | `ma_cross_context__pos_in_w2` | 0.00241 | 0.0156 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00239 | 0.0690 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00234 | 0.0501 |
| 13 | `ma_cross_context__adx_28` | 0.00232 | 0.0376 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00216 | 0.0442 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 4.06 ✅ |
| `ma_cross_context__bb_width_20` | 3.97 ✅ |
| `ma_cross_context__pos_in_w2` | 3.83 ✅ |
| `ma_cross_context__dist_low_w2` | 3.69 ✅ |
| `ma_cross_context__dist_low_w1` | 3.12 ✅ |
| `ma_cross_context__vol_rank_200` | 2.06 ✅ |
| `ma_geometry__dist_max_20` | 1.96 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.80 ✅ |
| `ma_cross_context__adx_28` | 1.77 ✅ |
| `ma_geometry__bar_above_long` | 1.63 ✅ |
| `ma_geometry__body` | 1.51 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.34 ✅ |
| `ma_cross_context__adx_change_1` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01272, top_mi=0.7328, max_vif=4.06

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
