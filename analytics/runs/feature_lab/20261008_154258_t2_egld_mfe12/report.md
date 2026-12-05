# Feature Lab: t2_egld_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01562 | 0.0821 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01555 | 0.0167 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01485 | 0.0265 |
| 4 | `ma_geometry_ext__atr_vs_dist` | 0.01438 | 0.0240 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.01423 | 0.0238 |
| 6 | `ma_cross_context__adx_14` | 0.01220 | 0.0063 |
| 7 | `ma_geometry__slope_short_streak` | 0.00832 | 0.0527 |
| 8 | `ma_cross_context__adx_change_1` | 0.00810 | 0.0120 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00748 | 0.0087 |
| 10 | `ma_geometry__dist` | 0.00726 | 0.0114 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00570 | 0.0088 |
| 12 | `ma_geometry__n_cross_50` | 0.00515 | 0.0057 |
| 13 | `ma_geometry__approach_gap` | 0.00364 | 0.0041 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00217 | 0.0070 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 3.65 ✅ |
| `ma_cross_context__adx_slope_5` | 3.57 ✅ |
| `ma_geometry__dist` | 1.82 ✅ |
| `ma_cross_context__vol_rank_200` | 1.79 ✅ |
| `ma_geometry__slope_short_streak` | 1.74 ✅ |
| `ma_cross_context__adx_14` | 1.69 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.59 ✅ |
| `ma_cross_context__bb_width_20` | 1.58 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.50 ✅ |
| `ma_geometry__approach_gap` | 1.36 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_geometry__n_cross_50` | 1.14 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01562, top_mi=0.0821, max_vif=3.65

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
