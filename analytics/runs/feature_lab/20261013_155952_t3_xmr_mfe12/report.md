# Feature Lab: t3_xmr_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_acc` | 0.01538 | 0.0170 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01069 | 0.0238 |
| 3 | `ma_geometry__dist_z_50` | 0.00846 | 0.0000 |
| 4 | `ma_cross_context__di_minus` | 0.00672 | 0.0202 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00495 | 0.0022 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00309 | 0.0217 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00303 | 0.0126 |
| 8 | `ma_cross_context__cusum_flips_96` | 0.00297 | 0.0354 |
| 9 | `ma_geometry__approach_gap` | 0.00283 | 0.0326 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00275 | 0.0386 |
| 11 | `ma_geometry__lower_wick` | 0.00246 | 0.0000 |
| 12 | `ma_cross_context__adx_rank_200` | 0.00234 | 0.0257 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00229 | 0.0176 |
| 14 | `ma_geometry__dist_std_20` | 0.00195 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.08 ✅ |
| `ma_cross_context__adx_rank_200` | 2.58 ✅ |
| `ma_cross_context__di_minus` | 1.68 ✅ |
| `ma_cross_context__dist_low_w1` | 1.56 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.48 ✅ |
| `ma_geometry__dist_std_20` | 1.44 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.36 ✅ |
| `ma_geometry__dist_acc` | 1.34 ✅ |
| `ma_geometry__dist_z_50` | 1.33 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01538, top_mi=0.0386, max_vif=3.08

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

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
