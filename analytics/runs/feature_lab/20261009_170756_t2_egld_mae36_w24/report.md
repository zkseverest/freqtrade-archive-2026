# Feature Lab: t2_egld_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.02102 | 0.0036 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01632 | 0.1394 |
| 3 | `ma_geometry__bar_range` | 0.00754 | 0.0380 |
| 4 | `ma_geometry__dist_max_20` | 0.00658 | 0.0000 |
| 5 | `ma_cross_context__adx_change_1` | 0.00648 | 0.0043 |
| 6 | `ma_geometry__upper_wick` | 0.00628 | 0.0212 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00536 | 0.0655 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00423 | 0.0603 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00344 | 0.0015 |
| 10 | `ma_geometry__body` | 0.00310 | 0.0201 |
| 11 | `ma_cross_context__adx_28` | 0.00276 | 0.0267 |
| 12 | `ma_geometry__slope_short_streak` | 0.00243 | 0.0592 |
| 13 | `ma_geometry_ext__slope_rank_short_100` | 0.00239 | 0.0484 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00223 | 0.0741 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 3.82 ✅ |
| `ma_geometry__slope_short_streak` | 2.61 ✅ |
| `ma_geometry__dist_max_20` | 2.35 ✅ |
| `ma_cross_context__dist_low_w1` | 1.98 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.91 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.84 ✅ |
| `ma_cross_context__adx_change_1` | 1.81 ✅ |
| `ma_geometry__bar_range` | 1.77 ✅ |
| `ma_cross_context__vol_rank_200` | 1.65 ✅ |
| `ma_cross_context__bb_width_20` | 1.61 ✅ |
| `ma_geometry__body` | 1.59 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.54 ✅ |
| `ma_cross_context__adx_28` | 1.53 ✅ |
| `ma_geometry__upper_wick` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02102, top_mi=0.1394, max_vif=3.82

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
