# Feature Lab: t3_eth_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02353 | 0.0330 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01573 | 0.0249 |
| 3 | `ma_geometry__dist_std_20` | 0.01353 | 0.0086 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00886 | 0.0151 |
| 5 | `ma_geometry__slope_long_3` | 0.00735 | 0.0264 |
| 6 | `ma_geometry__dist_z_50` | 0.00730 | 0.0000 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00585 | 0.0200 |
| 8 | `ma_cross_context__natr_14` | 0.00470 | 0.0444 |
| 9 | `ma_geometry__approach_gap` | 0.00411 | 0.0000 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00401 | 0.0279 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00390 | 0.0413 |
| 12 | `ma_geometry__slope_long_5` | 0.00370 | 0.0326 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00345 | 0.0331 |
| 14 | `ma_cross_context__rvol_ratio_10_50` | 0.00256 | 0.0570 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_5` | 7.61 ⚠️ |
| `ma_geometry__slope_long_3` | 6.25 ⚠️ |
| `ma_cross_context__vol_rank_200` | 2.77 ✅ |
| `ma_cross_context__vol_x_adx` | 2.36 ✅ |
| `ma_geometry__dist_z_50` | 1.92 ✅ |
| `ma_cross_context__natr_14` | 1.60 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.54 ✅ |
| `ma_cross_context__dist_low_m1` | 1.50 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.42 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.34 ✅ |
| `ma_geometry__dist_std_20` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02353, top_mi=0.0570, max_vif=7.61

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
