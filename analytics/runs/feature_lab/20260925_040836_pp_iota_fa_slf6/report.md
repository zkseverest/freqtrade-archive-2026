# Feature Lab: pp_iota_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.03249 | 0.0079 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.01229 | 0.0083 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.00835 | 0.0000 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.00743 | 0.0123 |
| 5 | `ma_geometry__dist_z_50` | 0.00598 | 0.0000 |
| 6 | `ma_geometry__approach_gap` | 0.00528 | 0.0193 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00526 | 0.0048 |
| 8 | `ma_geometry_ext__dist_reg_slope_10` | 0.00449 | 0.0246 |
| 9 | `ma_geometry__dist_std_20` | 0.00367 | 0.0072 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00355 | 0.0293 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00352 | 0.0003 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00340 | 0.0000 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00325 | 0.0207 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00289 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 6.18 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 5.30 ⚠️ |
| `ma_geometry_ext__slope_short_std_20` | 2.62 ✅ |
| `ma_geometry__dist_std_20` | 2.46 ✅ |
| `ma_geometry__dist_z_50` | 2.44 ✅ |
| `ma_geometry_ext__px_vs_mid` | 2.00 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.98 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.86 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.33 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.29 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03249, top_mi=0.0293, max_vif=6.18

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
