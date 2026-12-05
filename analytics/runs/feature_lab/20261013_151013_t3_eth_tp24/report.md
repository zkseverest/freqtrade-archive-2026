# Feature Lab: t3_eth_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01800 | 0.0316 |
| 2 | `ma_cross_context__squeeze_age` | 0.00744 | 0.0032 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00719 | 0.0144 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00588 | 0.0020 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00527 | 0.0143 |
| 6 | `ma_cross_context__adx_28` | 0.00414 | 0.0228 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00393 | 0.0042 |
| 8 | `ma_cross_context__parkinson_20` | 0.00374 | 0.0100 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00362 | 0.0209 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00354 | 0.0258 |
| 11 | `ma_geometry__dist_max_20` | 0.00235 | 0.0174 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00234 | 0.0036 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00231 | 0.0109 |
| 14 | `ma_geometry__prev_state_len` | 0.00158 | 0.0111 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.87 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.44 ⚠️ |
| `ma_geometry_ext__slope_short_std_20` | 2.46 ✅ |
| `ma_cross_context__adx_28` | 1.88 ✅ |
| `ma_cross_context__adx_slope_5` | 1.64 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.62 ✅ |
| `ma_cross_context__dist_high_w2` | 1.54 ✅ |
| `ma_geometry__dist_max_20` | 1.53 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.29 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.19 ✅ |
| `ma_geometry__prev_state_len` | 1.18 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01800, top_mi=0.0316, max_vif=9.87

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_squeeze_age](plots/joint_ma_cross_context_squeeze_age.png)
