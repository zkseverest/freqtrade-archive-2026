# Feature Lab: t3_1000shib_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01188 | 0.0314 |
| 2 | `ma_geometry_ext__px_vs_mid` | 0.00493 | 0.0185 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00465 | 0.0165 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.00416 | 0.0165 |
| 5 | `ma_geometry__dist_pct` | 0.00327 | 0.0000 |
| 6 | `ma_cross_context__range_w1` | 0.00320 | 0.0338 |
| 7 | `ma_geometry__bar_above_long` | 0.00270 | 0.0000 |
| 8 | `ma_geometry__bar_range` | 0.00166 | 0.0000 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00155 | 0.0252 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00139 | 0.0104 |
| 11 | `ma_cross_context__cusum_fill_neg_f` | 0.00130 | 0.0197 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00130 | 0.0184 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00116 | 0.0004 |
| 14 | `ma_geometry__n_cross_100` | 0.00072 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 6.73 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 5.75 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.99 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.33 ✅ |
| `ma_geometry__bar_above_long` | 4.31 ✅ |
| `ma_geometry__dist_pct` | 2.63 ✅ |
| `ma_cross_context__vol_rank_200` | 1.59 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.44 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.28 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.16 ✅ |
| `ma_cross_context__range_w1` | 1.15 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.12 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01188, top_mi=0.0338, max_vif=6.73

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
