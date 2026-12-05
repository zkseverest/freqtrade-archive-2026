# Feature Lab: pp_band_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.01503 | 0.3255 |
| 2 | `ma_cross_context__parkinson_20` | 0.01268 | 0.6889 |
| 3 | `ma_geometry__bar_range` | 0.00885 | 0.0114 |
| 4 | `ma_geometry__slope_short_10` | 0.00769 | 0.0208 |
| 5 | `ma_cross_context__pos_in_w2` | 0.00741 | 0.0394 |
| 6 | `ma_cross_context__natr_14` | 0.00720 | 1.1134 |
| 7 | `ma_geometry__bar_above_long` | 0.00645 | 0.0488 |
| 8 | `ma_geometry__dist_max_20` | 0.00586 | 0.0161 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00574 | 0.0121 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00503 | 0.0134 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00374 | 0.0238 |
| 12 | `ma_geometry__approach_gap` | 0.00332 | 0.0114 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00287 | 0.0411 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00246 | 0.2377 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 7.68 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.75 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.20 ✅ |
| `ma_cross_context__vol_rank_200` | 2.03 ✅ |
| `ma_cross_context__pos_in_w2` | 1.67 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.62 ✅ |
| `ma_geometry__dist_max_20` | 1.55 ✅ |
| `ma_geometry__bar_above_long` | 1.41 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.38 ✅ |
| `ma_geometry__slope_short_10` | 1.30 ✅ |
| `ma_geometry__approach_gap` | 1.28 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.26 ✅ |
| `ma_geometry__bar_range` | 1.25 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01503, top_mi=1.1134, max_vif=7.68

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
