# Feature Lab: pp_dot_fa_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01194 | 0.0108 |
| 2 | `ma_cross_context__di_ratio` | 0.00781 | 0.0057 |
| 3 | `ma_cross_context__di_agree_dir` | 0.00568 | 0.0014 |
| 4 | `ma_geometry__upper_wick` | 0.00553 | 0.0223 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00398 | 0.0402 |
| 6 | `ma_geometry__slope_long_20` | 0.00337 | 0.0324 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00314 | 0.0101 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00254 | 0.0154 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00254 | 0.0102 |
| 10 | `ma_cross_context__parkinson_20` | 0.00237 | 0.0285 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00230 | 0.0357 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00211 | 0.0265 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00186 | 0.0392 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00141 | 0.0236 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.54 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.63 ✅ |
| `ma_cross_context__bb_width_rank_200` | 4.07 ✅ |
| `ma_cross_context__vol_rank_200` | 2.78 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.38 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.08 ✅ |
| `ma_cross_context__di_ratio` | 1.85 ✅ |
| `ma_geometry__slope_long_20` | 1.80 ✅ |
| `ma_cross_context__dist_low_w2` | 1.45 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.26 ✅ |
| `ma_cross_context__di_agree_dir` | 1.15 ✅ |
| `ma_cross_context__cusum_net_f` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01194, top_mi=0.0402, max_vif=6.54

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

![joint_ma_cross_context_di_agree_dir](plots/joint_ma_cross_context_di_agree_dir.png)

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)
