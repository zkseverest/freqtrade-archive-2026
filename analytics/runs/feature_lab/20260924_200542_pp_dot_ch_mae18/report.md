# Feature Lab: pp_dot_ch_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.01389 | 0.0354 |
| 2 | `ma_cross_context__bb_width_20` | 0.01300 | 0.0399 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00920 | 0.0120 |
| 4 | `ma_cross_context__adx_28` | 0.00905 | 0.0763 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00668 | 0.0202 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00483 | 0.0000 |
| 7 | `ma_cross_context__squeeze_age` | 0.00437 | 0.0069 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00353 | 0.0195 |
| 9 | `ma_geometry__upper_wick` | 0.00342 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00309 | 0.0097 |
| 11 | `ma_geometry__dist_min_20` | 0.00262 | 0.0000 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00222 | 0.0000 |
| 13 | `ma_geometry__dist_z_50` | 0.00161 | 0.0000 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00112 | 0.0432 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ribbon_width` | 3.02 ✅ |
| `ma_geometry__dist_min_20` | 2.86 ✅ |
| `ma_geometry__dist_z_50` | 2.85 ✅ |
| `ma_cross_context__dist_high_w2` | 2.54 ✅ |
| `ma_cross_context__adx_28` | 2.27 ✅ |
| `ma_cross_context__vol_rank_200` | 1.78 ✅ |
| `ma_cross_context__bb_width_20` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.34 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.33 ✅ |
| `ma_cross_context__squeeze_age` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.15 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01389, top_mi=0.0763, max_vif=3.02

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
