# Feature Lab: t3_btc_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.04890 | 0.0239 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01489 | 0.0548 |
| 3 | `ma_cross_context__adx_14` | 0.01242 | 0.0263 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00838 | 0.0047 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00796 | 0.0068 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00685 | 0.0072 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00623 | 0.0721 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00478 | 0.0238 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00405 | 0.0434 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00319 | 0.0865 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00314 | 0.0487 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00301 | 0.0344 |
| 13 | `ma_geometry__bar_above_long` | 0.00261 | 0.0407 |
| 14 | `ma_geometry__dist_std_20` | 0.00252 | 0.0294 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.71 ✅ |
| `ma_cross_context__adx_14` | 2.22 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.78 ✅ |
| `ma_geometry__dist_std_20` | 1.76 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.70 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_cross_context__dist_high_w2` | 1.52 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.36 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.28 ✅ |
| `ma_geometry__bar_above_long` | 1.28 ✅ |
| `ma_cross_context__adx_slope_5` | 1.22 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04890, top_mi=0.0865, max_vif=2.71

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
