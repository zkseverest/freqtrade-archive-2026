# Feature Lab: t2_doge_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01890 | 0.2321 |
| 2 | `ma_cross_context__adx_change_1` | 0.01126 | 0.0272 |
| 3 | `ma_cross_context__cusum_fill_pos_f` | 0.00837 | 0.0242 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00662 | 0.0331 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.00599 | 0.0516 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.00495 | 0.0966 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00459 | 0.0223 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00376 | 0.0621 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00365 | 0.0199 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00365 | 0.0528 |
| 11 | `ma_geometry__approach_gap` | 0.00336 | 0.0174 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00309 | 0.0059 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00305 | 0.0270 |
| 14 | `ma_geometry__slope_long_5` | 0.00269 | 0.0652 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.55 ✅ |
| `ma_cross_context__dist_high_w1` | 2.19 ✅ |
| `ma_cross_context__dist_high_w2` | 1.97 ✅ |
| `ma_cross_context__bb_width_20` | 1.84 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 1.84 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.80 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.77 ✅ |
| `ma_cross_context__dist_low_w1` | 1.76 ✅ |
| `ma_geometry__slope_long_5` | 1.65 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.47 ✅ |
| `ma_cross_context__adx_change_1` | 1.32 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.15 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01890, top_mi=0.2321, max_vif=2.55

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)
