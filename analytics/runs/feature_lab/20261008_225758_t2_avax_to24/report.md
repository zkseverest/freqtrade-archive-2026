# Feature Lab: t2_avax_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.02113 | 0.0651 |
| 2 | `ma_geometry__bar_range` | 0.01780 | 0.0410 |
| 3 | `ma_geometry__dist_std_20` | 0.01644 | 0.0836 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.00862 | 0.0163 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00773 | 0.0154 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00710 | 0.0000 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00686 | 0.0001 |
| 8 | `ma_cross_context__bb_width_20` | 0.00643 | 0.0181 |
| 9 | `ma_geometry__dist_lag5` | 0.00383 | 0.0047 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00378 | 0.0091 |
| 11 | `ma_cross_context__adx_28` | 0.00372 | 0.0254 |
| 12 | `ma_geometry__body` | 0.00364 | 0.0000 |
| 13 | `ma_geometry__upper_wick` | 0.00341 | 0.0272 |
| 14 | `ma_geometry__approach_gap` | 0.00325 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 3.55 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.54 ✅ |
| `ma_geometry__bar_range` | 1.98 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.79 ✅ |
| `ma_cross_context__vol_x_adx` | 1.77 ✅ |
| `ma_geometry__approach_gap` | 1.66 ✅ |
| `ma_geometry__upper_wick` | 1.64 ✅ |
| `ma_geometry__dist_std_20` | 1.59 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.57 ✅ |
| `ma_cross_context__adx_28` | 1.45 ✅ |
| `ma_cross_context__bb_width_20` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.43 ✅ |
| `ma_geometry__dist_lag5` | 1.30 ✅ |
| `ma_cross_context__dist_low_w2` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02113, top_mi=0.0836, max_vif=3.55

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
