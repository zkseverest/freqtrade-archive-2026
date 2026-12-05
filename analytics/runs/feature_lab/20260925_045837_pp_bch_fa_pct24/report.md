# Feature Lab: pp_bch_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01198 | 0.0235 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.01071 | 0.0420 |
| 3 | `ma_geometry__dist_std_20` | 0.00910 | 0.0168 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00662 | 0.0224 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00622 | 0.0311 |
| 6 | `ma_cross_context__adx_change_1` | 0.00590 | 0.0202 |
| 7 | `ma_cross_context__bars_since_low_w1` | 0.00569 | 0.0143 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00489 | 0.0651 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00473 | 0.0455 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00372 | 0.0122 |
| 11 | `ma_geometry__slope_long_10` | 0.00363 | 0.0145 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00314 | 0.0241 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00203 | 0.0203 |
| 14 | `ma_geometry__dist_max_20` | 0.00178 | 0.0195 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 4.73 ✅ |
| `ma_cross_context__dist_high_m1` | 3.97 ✅ |
| `ma_geometry__dist_max_20` | 3.59 ✅ |
| `ma_cross_context__dist_low_w2` | 2.41 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.35 ✅ |
| `ma_geometry__slope_long_10` | 2.25 ✅ |
| `ma_cross_context__dist_low_w1` | 2.16 ✅ |
| `ma_geometry__dist_std_20` | 2.15 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.03 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.71 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.43 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.11 ✅ |
| `ma_cross_context__adx_change_1` | 1.05 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01198, top_mi=0.0651, max_vif=4.73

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
