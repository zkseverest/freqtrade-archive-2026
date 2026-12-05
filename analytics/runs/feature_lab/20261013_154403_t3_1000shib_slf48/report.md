# Feature Lab: t3_1000shib_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02362 | 0.0042 |
| 2 | `ma_cross_context__di_plus` | 0.01658 | 0.0150 |
| 3 | `ma_cross_context__gap_high_w1_m1` | 0.00455 | 0.0191 |
| 4 | `ma_cross_context__cusum_flips_96` | 0.00437 | 0.0033 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00299 | 0.0482 |
| 6 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00245 | 0.0384 |
| 7 | `ma_cross_context__range_w1` | 0.00210 | 0.0181 |
| 8 | `ma_geometry_ext__px_vs_mid` | 0.00193 | 0.0062 |
| 9 | `ma_geometry__efficiency_20` | 0.00193 | 0.0013 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00188 | 0.0094 |
| 11 | `ma_cross_context__adx_14` | 0.00178 | 0.0063 |
| 12 | `ma_geometry__slope_short_streak` | 0.00121 | 0.0203 |
| 13 | `ma_geometry__body_to_range` | 0.00060 | 0.0000 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00058 | 0.0084 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 4.90 ✅ |
| `ma_cross_context__dist_high_w1` | 4.41 ✅ |
| `ma_cross_context__range_w1` | 3.39 ✅ |
| `ma_cross_context__di_plus` | 2.63 ✅ |
| `ma_cross_context__vol_rank_200` | 2.26 ✅ |
| `ma_geometry__slope_short_streak` | 1.92 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.57 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.45 ✅ |
| `ma_cross_context__adx_14` | 1.38 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.26 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02362, top_mi=0.0482, max_vif=4.90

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
