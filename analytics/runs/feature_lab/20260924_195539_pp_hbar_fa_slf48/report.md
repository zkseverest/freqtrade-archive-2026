# Feature Lab: pp_hbar_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.01860 | 0.0035 |
| 2 | `ma_geometry__bar_range` | 0.01296 | 0.0000 |
| 3 | `ma_cross_context__cusum_fill_neg_f` | 0.01005 | 0.0103 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00920 | 0.0238 |
| 5 | `ma_cross_context__parkinson_20` | 0.00915 | 0.0279 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00592 | 0.0008 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00355 | 0.0103 |
| 8 | `ma_cross_context__adx_28` | 0.00349 | 0.0087 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00333 | 0.0207 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00329 | 0.0180 |
| 11 | `ma_geometry__px_vs_long_pct` | 0.00295 | 0.0000 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00227 | 0.0074 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00223 | 0.0230 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00205 | 0.0155 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_neg_s` | 3.04 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.84 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.82 ✅ |
| `ma_cross_context__vol_rank_200` | 2.12 ✅ |
| `ma_geometry__px_vs_long_pct` | 1.71 ✅ |
| `ma_cross_context__dist_high_w1` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.52 ✅ |
| `ma_cross_context__adx_28` | 1.43 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.22 ✅ |
| `ma_geometry__bar_range` | 1.20 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.19 ✅ |
| `ma_cross_context__dist_low_m1` | 1.16 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01860, top_mi=0.0279, max_vif=3.04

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
