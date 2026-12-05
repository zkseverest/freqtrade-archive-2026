# Feature Lab: t2_avax_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry__dist_std_20` | 0.02020 | 0.0697 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01554 | 0.0015 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01384 | 0.0194 |
| 4 | `ma_cross_context__di_plus` | 0.01089 | 0.0305 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00975 | 0.0091 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00871 | 0.0026 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00645 | 0.0210 |
| 8 | `ma_geometry__efficiency_20` | 0.00559 | 0.0159 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00518 | 0.0239 |
| 10 | `ma_cross_context__bb_width_20` | 0.00487 | 0.0299 |
| 11 | `ma_geometry__body_to_range` | 0.00483 | 0.0030 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00423 | 0.0141 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00269 | 0.0000 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00257 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_std_20` | 2.51 ✅ |
| `ma_cross_context__dist_high_w1` | 2.44 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.26 ✅ |
| `ma_cross_context__di_plus` | 2.06 ✅ |
| `ma_cross_context__cusum_net_s` | 1.88 ✅ |
| `ma_cross_context__bb_width_20` | 1.74 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.43 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.42 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.40 ✅ |
| `ma_geometry__efficiency_20` | 1.39 ✅ |
| `ma_cross_context__adx_slope_5` | 1.32 ✅ |
| `ma_cross_context__pos_in_m1` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02020, top_mi=0.0697, max_vif=2.51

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
