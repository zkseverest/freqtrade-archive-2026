# Feature Lab: pp_band_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01262 | 0.0130 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01118 | 0.0047 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.00853 | 0.0107 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00599 | 0.0072 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00456 | 0.0000 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.00409 | 0.0122 |
| 7 | `ma_cross_context__atr_change_10` | 0.00400 | 0.0083 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00395 | 0.0136 |
| 9 | `ma_geometry__slope_short_10` | 0.00375 | 0.0029 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00367 | 0.0147 |
| 11 | `ma_geometry_ext__curv_long_10` | 0.00343 | 0.0079 |
| 12 | `ma_geometry__prev_state_len` | 0.00259 | 0.0188 |
| 13 | `ma_cross_context__bb_width_20` | 0.00249 | 0.0049 |
| 14 | `ma_geometry__slope_agree` | 0.00139 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 2.05 ✅ |
| `ma_cross_context__atr_change_10` | 2.04 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.96 ✅ |
| `ma_cross_context__dist_low_w2` | 1.83 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.69 ✅ |
| `ma_cross_context__pos_in_m1` | 1.69 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.63 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.61 ✅ |
| `ma_cross_context__bb_width_20` | 1.46 ✅ |
| `ma_geometry__slope_agree` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.43 ✅ |
| `ma_geometry__prev_state_len` | 1.42 ✅ |
| `ma_geometry__slope_short_10` | 1.41 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01262, top_mi=0.0188, max_vif=2.05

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
