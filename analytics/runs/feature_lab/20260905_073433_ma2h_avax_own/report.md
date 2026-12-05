# Feature Lab: ma2h_avax_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.0, 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **129**
- After correlation prune: **100**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.03180 | 0.2644 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01084 | 0.0167 |
| 3 | `ma_geometry__dist_z_50` | 0.00770 | 0.0288 |
| 4 | `ma_cross_context__natr_14` | 0.00735 | 0.4219 |
| 5 | `ma_geometry__slope_short_10` | 0.00735 | 0.0187 |
| 6 | `ma_cross_context__di_ratio` | 0.00482 | 0.0236 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00460 | 0.0053 |
| 8 | `ma_geometry__px_vs_long_pct` | 0.00311 | 0.0614 |
| 9 | `ma_geometry__cross_strength` | 0.00297 | 0.0126 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00206 | 0.0177 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00188 | 0.0723 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00158 | 0.0452 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00116 | 0.0474 |
| 14 | `ma_geometry__n_cross_50` | 0.00092 | 0.0323 |
| 15 | `ma_geometry_ext__dist_curv_10` | 0.00068 | 0.0090 |
| 16 | `ma_cross_context__di_agree_dir` | 0.00024 | 0.0100 |
| 17 | `ma_cross_context__cusum_last_sign_s` | 0.00021 | 0.0173 |
| 18 | `ma_geometry__state_sign` | 0.00006 | 0.0392 |
| 19 | `ma_cross_context__cusum_rate_96` | 0.00003 | 0.1627 |
| 20 | `ma_geometry__signal_dir` | 0.00000 | 0.0086 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.55 ⚠️ |
| `ma_geometry__cross_strength` | 5.33 ⚠️ |
| `ma_geometry__signal_dir` | 5.28 ⚠️ |
| `ma_cross_context__natr_14` | 4.91 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.46 ✅ |
| `ma_geometry__px_vs_long_pct` | 4.17 ✅ |
| `ma_geometry__state_sign` | 4.16 ✅ |
| `ma_cross_context__di_ratio` | 3.95 ✅ |
| `ma_geometry__dist_z_50` | 3.82 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.71 ✅ |
| `ma_cross_context__dist_high_w2` | 2.55 ✅ |
| `ma_geometry__slope_short_10` | 2.45 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.16 ✅ |
| `ma_cross_context__vol_x_adx` | 1.94 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.85 ✅ |
| `ma_cross_context__dist_low_w2` | 1.68 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.65 ✅ |
| `ma_geometry__n_cross_50` | 1.61 ✅ |
| `ma_cross_context__di_agree_dir` | 1.42 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03180, top_mi=0.4219, max_vif=6.55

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
