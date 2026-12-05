# Feature Lab: t2_egld_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.04920 | 0.0770 |
| 2 | `ma_geometry__bar_range` | 0.02056 | 0.0484 |
| 3 | `ma_geometry__slope_short_streak` | 0.01386 | 0.0100 |
| 4 | `ma_cross_context__dist_high_w2` | 0.01381 | 0.0580 |
| 5 | `ma_geometry__efficiency_20` | 0.01062 | 0.0201 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.01056 | 0.0040 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00868 | 0.0001 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00675 | 0.0085 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00639 | 0.0307 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00507 | 0.0348 |
| 11 | `ma_geometry__slope_short_10` | 0.00319 | 0.0000 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00194 | 0.0140 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00154 | 0.0559 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00154 | 0.0033 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_short_10` | 4.29 ✅ |
| `ma_geometry__slope_short_streak` | 4.01 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.28 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.24 ✅ |
| `ma_cross_context__dist_high_w1` | 2.16 ✅ |
| `ma_cross_context__bb_width_20` | 1.97 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.72 ✅ |
| `ma_cross_context__dist_high_w2` | 1.56 ✅ |
| `ma_geometry__bar_range` | 1.40 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.32 ✅ |
| `ma_cross_context__dist_low_w2` | 1.31 ✅ |
| `ma_geometry__efficiency_20` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.23 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04920, top_mi=0.0770, max_vif=4.29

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
