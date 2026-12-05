# Feature Lab: pp_band_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01556 | 0.0310 |
| 2 | `ma_cross_context__bb_width_20` | 0.01403 | 0.2848 |
| 3 | `ma_cross_context__adx_28` | 0.01043 | 0.0266 |
| 4 | `ma_geometry__efficiency_20` | 0.01004 | 0.0073 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00993 | 0.0886 |
| 6 | `ma_geometry__dist_max_20` | 0.00885 | 0.0295 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00845 | 0.0191 |
| 8 | `ma_geometry__slope_agree` | 0.00770 | 0.0128 |
| 9 | `ma_cross_context__adx_change_1` | 0.00694 | 0.0126 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00645 | 0.0380 |
| 11 | `ma_geometry__dist_z_50` | 0.00631 | 0.0169 |
| 12 | `ma_geometry_ext__dist_reg_r2_10` | 0.00608 | 0.0191 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00529 | 0.2253 |
| 14 | `ma_cross_context__di_plus` | 0.00485 | 0.0156 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 2.93 ✅ |
| `ma_cross_context__dist_low_w2` | 2.68 ✅ |
| `ma_geometry__dist_z_50` | 2.17 ✅ |
| `ma_geometry__dist_max_20` | 1.93 ✅ |
| `ma_cross_context__adx_28` | 1.76 ✅ |
| `ma_cross_context__dist_high_w1` | 1.71 ✅ |
| `ma_cross_context__vol_rank_200` | 1.71 ✅ |
| `ma_cross_context__bb_width_20` | 1.68 ✅ |
| `ma_cross_context__di_plus` | 1.65 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.42 ✅ |
| `ma_cross_context__adx_change_1` | 1.38 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.35 ✅ |
| `ma_geometry__slope_agree` | 1.31 ✅ |
| `ma_geometry__efficiency_20` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01556, top_mi=0.2848, max_vif=2.93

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)
