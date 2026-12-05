# Feature Lab: pp_dot_ch_slf12_w24

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.02643 | 0.0063 |
| 2 | `ma_cross_context__adx_slope_5` | 0.02278 | 0.0214 |
| 3 | `ma_cross_context__atr_change_10` | 0.01544 | 0.0394 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00837 | 0.0183 |
| 5 | `ma_geometry__dist_max_20` | 0.00791 | 0.0000 |
| 6 | `ma_geometry__efficiency_20` | 0.00747 | 0.0007 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00648 | 0.0247 |
| 8 | `ma_cross_context__adx_change_1` | 0.00526 | 0.0057 |
| 9 | `ma_geometry__n_cross_100` | 0.00519 | 0.0000 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00485 | 0.0391 |
| 11 | `ma_cross_context__range_w1` | 0.00484 | 0.0147 |
| 12 | `ma_geometry__dist_z_50` | 0.00457 | 0.0108 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00384 | 0.0237 |
| 14 | `ma_geometry_ext__ribbon_order` | 0.00365 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 3.49 ✅ |
| `ma_cross_context__adx_change_1` | 3.24 ✅ |
| `ma_cross_context__adx_slope_5` | 3.07 ✅ |
| `ma_geometry__dist_max_20` | 2.30 ✅ |
| `ma_cross_context__atr_change_10` | 1.84 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.83 ✅ |
| `ma_cross_context__range_w1` | 1.56 ✅ |
| `ma_cross_context__vol_x_adx` | 1.51 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.51 ✅ |
| `ma_cross_context__bb_width_20` | 1.49 ✅ |
| `ma_geometry__efficiency_20` | 1.48 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.28 ✅ |
| `ma_geometry__n_cross_100` | 1.27 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02643, top_mi=0.0394, max_vif=3.49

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)
