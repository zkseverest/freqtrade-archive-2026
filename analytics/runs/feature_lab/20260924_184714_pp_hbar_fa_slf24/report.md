# Feature Lab: pp_hbar_fa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01703 | 0.0060 |
| 2 | `ma_geometry__dist_std_20` | 0.00438 | 0.0002 |
| 3 | `ma_geometry__bar_range` | 0.00435 | 0.0064 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00368 | 0.0167 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00291 | 0.0242 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00266 | 0.0077 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00219 | 0.0327 |
| 8 | `ma_cross_context__parkinson_20` | 0.00184 | 0.0160 |
| 9 | `ma_geometry__slope_short_streak` | 0.00165 | 0.0306 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00158 | 0.0089 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00154 | 0.0077 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00153 | 0.0000 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00123 | 0.0107 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00091 | 0.0414 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_short_std_20` | 2.81 ✅ |
| `ma_geometry__dist_std_20` | 2.78 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.28 ✅ |
| `ma_cross_context__vol_rank_200` | 2.22 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.20 ✅ |
| `ma_cross_context__parkinson_20` | 1.57 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.52 ✅ |
| `ma_geometry__bar_range` | 1.47 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.31 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.18 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.15 ✅ |
| `ma_cross_context__cusum_net_s` | 1.11 ✅ |
| `ma_geometry__slope_short_streak` | 1.10 ✅ |
| `ma_cross_context__dist_low_m1` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01703, top_mi=0.0414, max_vif=2.81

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
