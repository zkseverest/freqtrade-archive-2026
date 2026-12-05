# Feature Lab: pp_band_fa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__cusum_flips_96` | 0.01432 | 0.0132 |
| 2 | `ma_cross_context__range_w1` | 0.01002 | 0.0165 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00884 | 0.0182 |
| 4 | `ma_cross_context__bb_width_20` | 0.00818 | 0.0325 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00775 | 0.0481 |
| 6 | `ma_geometry__dist_acc` | 0.00681 | 0.0053 |
| 7 | `ma_geometry_ext__mid_vs_long` | 0.00642 | 0.0493 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00634 | 0.0196 |
| 9 | `ma_cross_context__atr_change_10` | 0.00628 | 0.0141 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00541 | 0.0096 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00453 | 0.0560 |
| 12 | `ma_geometry__dist` | 0.00451 | 0.0406 |
| 13 | `ma_geometry__slope_long_20` | 0.00381 | 0.0113 |
| 14 | `ma_cross_context__cusum_net_f` | 0.00374 | 0.0225 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.60 ✅ |
| `ma_cross_context__vol_x_adx` | 2.12 ✅ |
| `ma_cross_context__range_w1` | 1.96 ✅ |
| `ma_geometry__dist` | 1.95 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.68 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.60 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.60 ✅ |
| `ma_cross_context__atr_change_10` | 1.59 ✅ |
| `ma_geometry__dist_acc` | 1.54 ✅ |
| `ma_cross_context__bb_width_20` | 1.44 ✅ |
| `ma_geometry__slope_long_20` | 1.30 ✅ |
| `ma_cross_context__cusum_net_f` | 1.26 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01432, top_mi=0.0560, max_vif=2.60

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

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
