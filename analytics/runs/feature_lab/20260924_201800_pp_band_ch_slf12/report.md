# Feature Lab: pp_band_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02769 | 0.0090 |
| 2 | `ma_cross_context__parkinson_20` | 0.00694 | 0.0230 |
| 3 | `ma_geometry__dist_lag1` | 0.00665 | 0.0000 |
| 4 | `ma_geometry__efficiency_20` | 0.00615 | 0.0000 |
| 5 | `ma_geometry__bar_range` | 0.00508 | 0.0000 |
| 6 | `ma_cross_context__natr_14` | 0.00488 | 0.0179 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00429 | 0.0037 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00316 | 0.0155 |
| 9 | `ma_geometry__slope_short_10` | 0.00253 | 0.0179 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00251 | 0.0194 |
| 11 | `ma_geometry__dist_acc` | 0.00226 | 0.0025 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00224 | 0.0219 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00191 | 0.0018 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00162 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 5.75 ⚠️ |
| `ma_cross_context__natr_14` | 5.69 ⚠️ |
| `ma_geometry__dist_lag1` | 3.29 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.60 ✅ |
| `ma_geometry__dist_acc` | 1.91 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.86 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_cross_context__dist_low_w2` | 1.43 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.37 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.32 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.23 ✅ |
| `ma_geometry__bar_range` | 1.14 ✅ |
| `ma_geometry__slope_short_10` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02769, top_mi=0.0230, max_vif=5.75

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
