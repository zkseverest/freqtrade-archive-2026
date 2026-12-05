# Feature Lab: t3_1inch_slf18_w24

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02838 | 0.0245 |
| 2 | `ma_cross_context__pos_in_m1` | 0.02084 | 0.0084 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01196 | 0.0264 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00912 | 0.0312 |
| 5 | `ma_geometry__upper_wick` | 0.00865 | 0.0165 |
| 6 | `ma_cross_context__di_plus` | 0.00835 | 0.0227 |
| 7 | `ma_geometry__approach_gap` | 0.00720 | 0.0000 |
| 8 | `ma_cross_context__atr_change_10` | 0.00596 | 0.0150 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00585 | 0.0308 |
| 10 | `ma_geometry_ext__px_above_short_frac_20` | 0.00464 | 0.0068 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00436 | 0.0292 |
| 12 | `ma_geometry__n_cross_50` | 0.00433 | 0.0000 |
| 13 | `ma_geometry__dist_pct` | 0.00398 | 0.0065 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00361 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 2.71 ✅ |
| `ma_cross_context__dist_low_m1` | 2.15 ✅ |
| `ma_geometry__dist_pct` | 2.09 ✅ |
| `ma_cross_context__di_plus` | 2.06 ✅ |
| `ma_cross_context__dist_high_w2` | 1.84 ✅ |
| `ma_cross_context__vol_x_adx` | 1.62 ✅ |
| `ma_cross_context__atr_change_10` | 1.45 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.35 ✅ |
| `ma_geometry__n_cross_50` | 1.35 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.33 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.28 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |
| `ma_geometry__approach_gap` | 1.13 ✅ |
| `ma_cross_context__cusum_net_f` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02838, top_mi=0.0312, max_vif=2.71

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
