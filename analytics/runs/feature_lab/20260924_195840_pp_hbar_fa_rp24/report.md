# Feature Lab: pp_hbar_fa_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.00799 | 0.0000 |
| 2 | `ma_cross_context__bb_pos_20` | 0.00562 | 0.0508 |
| 3 | `ma_geometry__dist_z_50` | 0.00419 | 0.0031 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00415 | 0.0046 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00405 | 0.0053 |
| 6 | `ma_geometry__dist_lag1` | 0.00373 | 0.0000 |
| 7 | `ma_geometry__n_cross_100` | 0.00331 | 0.0000 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00226 | 0.0032 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00183 | 0.0368 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00167 | 0.0143 |
| 11 | `ma_cross_context__cusum_last_sign_f` | 0.00139 | 0.0072 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00133 | 0.0327 |
| 13 | `ma_cross_context__di_ratio` | 0.00127 | 0.0164 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_pos_20` | 3.53 ✅ |
| `ma_geometry__dist_z_50` | 2.74 ✅ |
| `ma_geometry__dist_lag1` | 2.25 ✅ |
| `ma_cross_context__di_ratio` | 2.19 ✅ |
| `ma_cross_context__dist_high_w2` | 2.14 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.02 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 1.95 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.95 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.52 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.37 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.16 ✅ |
| `ma_geometry__efficiency_20` | 1.04 ✅ |
| `ma_geometry__n_cross_100` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.00799, top_mi=0.0508, max_vif=3.53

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

![joint_ma_cross_context_bb_pos_20](plots/joint_ma_cross_context_bb_pos_20.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
