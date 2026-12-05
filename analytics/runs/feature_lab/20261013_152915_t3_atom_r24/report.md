# Feature Lab: t3_atom_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.03222 | 0.0269 |
| 2 | `ma_cross_context__adx_slope_5` | 0.03175 | 0.0085 |
| 3 | `ma_cross_context__parkinson_20` | 0.01133 | 0.2448 |
| 4 | `ma_cross_context__adx_28` | 0.00789 | 0.0120 |
| 5 | `ma_cross_context__bb_width_20` | 0.00675 | 0.1649 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00479 | 0.0671 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00476 | 0.0286 |
| 8 | `ma_cross_context__cusum_rate_96` | 0.00445 | 0.0120 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00444 | 0.0080 |
| 10 | `ma_geometry__dist` | 0.00299 | 0.0037 |
| 11 | `ma_cross_context__adx_14` | 0.00296 | 0.0094 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00241 | 0.0621 |
| 13 | `ma_geometry__efficiency_20` | 0.00185 | 0.0187 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00180 | 0.0041 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.36 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.56 ✅ |
| `ma_cross_context__adx_28` | 3.33 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.96 ✅ |
| `ma_cross_context__adx_14` | 2.74 ✅ |
| `ma_cross_context__dist_low_w1` | 2.62 ✅ |
| `ma_cross_context__dist_low_w2` | 1.98 ✅ |
| `ma_geometry__dist` | 1.80 ✅ |
| `ma_cross_context__dist_high_w2` | 1.70 ✅ |
| `ma_cross_context__adx_slope_5` | 1.61 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.54 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.44 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.29 ✅ |
| `ma_geometry__efficiency_20` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03222, top_mi=0.2448, max_vif=6.36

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
