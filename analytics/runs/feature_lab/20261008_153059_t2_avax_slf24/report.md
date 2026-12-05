# Feature Lab: t2_avax_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.01571 | 0.0000 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01375 | 0.0376 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01078 | 0.0027 |
| 4 | `ma_cross_context__adx_change_1` | 0.01001 | 0.0032 |
| 5 | `ma_cross_context__bb_width_20` | 0.00905 | 0.0025 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00862 | 0.0298 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00750 | 0.0332 |
| 8 | `ma_cross_context__parkinson_20` | 0.00586 | 0.0061 |
| 9 | `ma_cross_context__range_w1` | 0.00546 | 0.0158 |
| 10 | `ma_geometry__dist_min_20` | 0.00536 | 0.0000 |
| 11 | `ma_geometry__dist_lag5` | 0.00508 | 0.0076 |
| 12 | `ma_cross_context__di_plus` | 0.00465 | 0.0257 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00321 | 0.0053 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00250 | 0.0265 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.54 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.02 ⚠️ |
| `ma_geometry__dist_lag5` | 4.18 ✅ |
| `ma_geometry__dist_min_20` | 2.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.68 ✅ |
| `ma_cross_context__di_plus` | 2.52 ✅ |
| `ma_cross_context__adx_rank_200` | 1.64 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.46 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.43 ✅ |
| `ma_cross_context__range_w1` | 1.37 ✅ |
| `ma_cross_context__adx_change_1` | 1.30 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.25 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01571, top_mi=0.0376, max_vif=7.54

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
