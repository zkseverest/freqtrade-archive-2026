# Feature Lab: t3_xmr_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01283 | 0.0507 |
| 2 | `ma_geometry_ext__curv_long_10` | 0.00730 | 0.0100 |
| 3 | `ma_cross_context__di_minus` | 0.00531 | 0.0181 |
| 4 | `ma_cross_context__adx_14` | 0.00525 | 0.0282 |
| 5 | `ma_geometry__dist` | 0.00488 | 0.0216 |
| 6 | `ma_cross_context__dist_high_m1` | 0.00422 | 0.0316 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00395 | 0.0149 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00341 | 0.0255 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00321 | 0.0393 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00232 | 0.0116 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00219 | 0.0058 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00202 | 0.0089 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00186 | 0.0159 |
| 14 | `ma_geometry__upper_wick` | 0.00167 | 0.0214 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.73 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.20 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.25 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.04 ✅ |
| `ma_geometry__dist` | 1.72 ✅ |
| `ma_cross_context__di_minus` | 1.61 ✅ |
| `ma_cross_context__dist_high_m1` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.27 ✅ |
| `ma_cross_context__adx_14` | 1.26 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.17 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.16 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01283, top_mi=0.0507, max_vif=4.73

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
