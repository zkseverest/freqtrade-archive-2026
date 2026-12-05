# Feature Lab: pp_band_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.02663 | 0.3579 |
| 2 | `ma_geometry__slope_short_10` | 0.01890 | 0.0278 |
| 3 | `ma_geometry__body` | 0.00730 | 0.0150 |
| 4 | `ma_geometry__slope_long_20` | 0.00655 | 0.0213 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00620 | 0.0077 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00563 | 0.0549 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00560 | 0.0185 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00549 | 0.0431 |
| 9 | `ma_cross_context__di_minus` | 0.00525 | 0.0418 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00476 | 0.0060 |
| 11 | `ma_geometry_ext__slope_short_std_20` | 0.00386 | 0.0058 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00365 | 0.0702 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00301 | 0.0731 |
| 14 | `ma_geometry__bar_above_long` | 0.00301 | 0.0407 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_above_long` | 2.95 ✅ |
| `ma_cross_context__dist_low_w1` | 2.79 ✅ |
| `ma_geometry__slope_long_20` | 2.74 ✅ |
| `ma_cross_context__cusum_net_s` | 2.32 ✅ |
| `ma_cross_context__di_minus` | 2.19 ✅ |
| `ma_cross_context__dist_low_w2` | 2.08 ✅ |
| `ma_cross_context__bb_width_20` | 1.67 ✅ |
| `ma_geometry__body` | 1.65 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.64 ✅ |
| `ma_cross_context__vol_x_adx` | 1.43 ✅ |
| `ma_geometry__slope_short_10` | 1.36 ✅ |
| `ma_cross_context__adx_slope_5` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.18 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02663, top_mi=0.3579, max_vif=2.95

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
