# Feature Lab: t3_bnb_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01576 | 0.7354 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.01545 | 0.0871 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01472 | 0.0041 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01160 | 0.2370 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00924 | 0.0203 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00291 | 0.0272 |
| 7 | `ma_cross_context__di_agree_dir` | 0.00224 | 0.0160 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00221 | 0.0099 |
| 9 | `ma_cross_context__squeeze_age` | 0.00195 | 0.0899 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00061 | 0.0028 |
| 11 | `ma_geometry__dist_z_50` | 0.00012 | 0.0500 |
| 12 | `ma_geometry_ext__curv_short_5` | 0.00011 | 0.0206 |
| 13 | `ma_cross_context__expansion_age` | 0.00007 | 0.0171 |
| 14 | `ma_cross_context__rvol_ratio_10_50` | 0.00000 | 0.0612 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.29 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.05 ✅ |
| `ma_cross_context__dist_low_w1` | 1.90 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.82 ✅ |
| `ma_cross_context__parkinson_20` | 1.66 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.63 ✅ |
| `ma_cross_context__squeeze_age` | 1.52 ✅ |
| `ma_geometry__dist_z_50` | 1.48 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.45 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.40 ✅ |
| `ma_cross_context__expansion_age` | 1.35 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.33 ✅ |
| `ma_cross_context__di_agree_dir` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01576, top_mi=0.7354, max_vif=2.29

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
