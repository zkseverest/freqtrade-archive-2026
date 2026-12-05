# Feature Lab: t2_ltc_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_bars_since_s` | 0.01123 | 0.0007 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00803 | 0.0189 |
| 3 | `ma_geometry__lower_wick` | 0.00732 | 0.0314 |
| 4 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00673 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.00667 | 0.0093 |
| 6 | `ma_geometry__body_to_range` | 0.00622 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00457 | 0.0117 |
| 8 | `ma_geometry__upper_wick` | 0.00334 | 0.0241 |
| 9 | `ma_cross_context__bb_width_20` | 0.00306 | 0.0043 |
| 10 | `ma_geometry_ext__dist_reg_slope_10` | 0.00269 | 0.0000 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00145 | 0.0113 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00122 | 0.0000 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00087 | 0.0430 |
| 14 | `ma_geometry__efficiency_20` | 0.00080 | 0.0800 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 4.13 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.45 ✅ |
| `ma_cross_context__pos_in_w1` | 2.44 ✅ |
| `ma_cross_context__vol_rank_200` | 1.78 ✅ |
| `ma_geometry__body_to_range` | 1.47 ✅ |
| `ma_cross_context__bb_width_20` | 1.46 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.34 ✅ |
| `ma_geometry__upper_wick` | 1.33 ✅ |
| `ma_cross_context__atr_change_10` | 1.26 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.13 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01123, top_mi=0.0800, max_vif=4.13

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
