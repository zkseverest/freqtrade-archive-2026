# Feature Lab: pp_bch_ch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__efficiency_20` | 0.01584 | 0.0205 |
| 2 | `ma_cross_context__parkinson_20` | 0.01269 | 0.0254 |
| 3 | `ma_cross_context__bb_pos_20` | 0.01113 | 0.0295 |
| 4 | `ma_geometry__slope_long_20` | 0.00863 | 0.0009 |
| 5 | `ma_cross_context__di_plus` | 0.00858 | 0.0148 |
| 6 | `ma_geometry__lower_wick` | 0.00660 | 0.0000 |
| 7 | `ma_geometry__body` | 0.00581 | 0.0116 |
| 8 | `ma_geometry__slope_short_10` | 0.00434 | 0.0023 |
| 9 | `ma_geometry__bar_range` | 0.00399 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00312 | 0.0130 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00299 | 0.0194 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00238 | 0.0000 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00217 | 0.0317 |
| 14 | `ma_cross_context__range_w1` | 0.00176 | 0.0208 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_pos_20` | 3.56 ✅ |
| `ma_geometry__body` | 3.41 ✅ |
| `ma_cross_context__di_plus` | 2.39 ✅ |
| `ma_geometry__bar_range` | 1.61 ✅ |
| `ma_geometry__slope_long_20` | 1.58 ✅ |
| `ma_cross_context__vol_x_adx` | 1.49 ✅ |
| `ma_cross_context__parkinson_20` | 1.44 ✅ |
| `ma_geometry__lower_wick` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.11 ✅ |
| `ma_cross_context__range_w1` | 1.08 ✅ |
| `ma_geometry__slope_short_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01584, top_mi=0.0317, max_vif=3.56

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

![joint_ma_cross_context_bb_pos_20](plots/joint_ma_cross_context_bb_pos_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
