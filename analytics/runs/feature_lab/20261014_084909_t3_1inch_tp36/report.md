# Feature Lab: t3_1inch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.01252 | 0.0156 |
| 2 | `ma_cross_context__cusum_net_s` | 0.00963 | 0.0280 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00837 | 0.0291 |
| 4 | `ma_geometry_ext__px_above_short_frac_20` | 0.00614 | 0.0430 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00529 | 0.0043 |
| 6 | `ma_cross_context__bb_width_20` | 0.00520 | 0.0008 |
| 7 | `ma_geometry__efficiency_20` | 0.00452 | 0.0043 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00431 | 0.0053 |
| 9 | `ma_geometry__prev_state_len` | 0.00363 | 0.0299 |
| 10 | `ma_geometry__upper_wick` | 0.00300 | 0.0101 |
| 11 | `ma_cross_context__squeeze_age` | 0.00276 | 0.0059 |
| 12 | `ma_geometry__slope_agree` | 0.00272 | 0.0213 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00270 | 0.0212 |
| 14 | `ma_cross_context__parkinson_20` | 0.00240 | 0.0024 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.18 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.17 ✅ |
| `ma_cross_context__bb_width_20` | 3.65 ✅ |
| `ma_cross_context__parkinson_20` | 3.29 ✅ |
| `ma_cross_context__adx_slope_5` | 1.36 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.27 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.26 ✅ |
| `ma_geometry__prev_state_len` | 1.21 ✅ |
| `ma_cross_context__squeeze_age` | 1.21 ✅ |
| `ma_cross_context__dist_low_w2` | 1.21 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_geometry__slope_agree` | 1.05 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01252, top_mi=0.0430, max_vif=4.18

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)
