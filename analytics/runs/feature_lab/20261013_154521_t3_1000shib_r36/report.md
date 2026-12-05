# Feature Lab: t3_1000shib_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.00852 | 0.0266 |
| 2 | `ma_cross_context__di_ratio` | 0.00488 | 0.0263 |
| 3 | `ma_cross_context__bb_width_20` | 0.00465 | 0.3017 |
| 4 | `ma_cross_context__di_plus` | 0.00390 | 0.0195 |
| 5 | `ma_geometry__dist_z_50` | 0.00351 | 0.0230 |
| 6 | `ma_geometry__dist_min_20` | 0.00307 | 0.0038 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00304 | 0.0150 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00304 | 0.0500 |
| 9 | `ma_geometry__lower_wick` | 0.00301 | 0.0158 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00268 | 0.0535 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00251 | 0.0128 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00213 | 0.0694 |
| 13 | `ma_geometry__n_cross_50` | 0.00197 | 0.0733 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00195 | 0.0596 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 8.30 ⚠️ |
| `ma_cross_context__di_ratio` | 6.41 ⚠️ |
| `ma_cross_context__di_plus` | 6.34 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 4.73 ✅ |
| `ma_cross_context__dist_low_m1` | 3.79 ✅ |
| `ma_geometry__dist_z_50` | 2.32 ✅ |
| `ma_cross_context__dist_low_w2` | 1.94 ✅ |
| `ma_geometry__dist_min_20` | 1.90 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.58 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.56 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.25 ✅ |
| `ma_cross_context__bb_width_20` | 1.23 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__n_cross_50` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00852, top_mi=0.3017, max_vif=8.30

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
