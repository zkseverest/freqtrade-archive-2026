# Feature Lab: t3_xmr_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01594 | 0.0065 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01068 | 0.0072 |
| 3 | `ma_cross_context__pos_in_m1` | 0.00792 | 0.0053 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00738 | 0.0223 |
| 5 | `ma_geometry__dist_acc` | 0.00729 | 0.0071 |
| 6 | `ma_cross_context__parkinson_20` | 0.00672 | 0.0169 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00371 | 0.0128 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00363 | 0.0072 |
| 9 | `ma_geometry__dist_lag5` | 0.00308 | 0.0011 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00260 | 0.0021 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00244 | 0.0157 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00222 | 0.0197 |
| 13 | `ma_cross_context__bb_width_20` | 0.00193 | 0.0328 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00156 | 0.0030 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 5.07 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.61 ✅ |
| `ma_cross_context__bb_width_20` | 4.59 ✅ |
| `ma_cross_context__dist_high_m1` | 4.00 ✅ |
| `ma_cross_context__vol_rank_200` | 2.62 ✅ |
| `ma_cross_context__vol_x_adx` | 2.31 ✅ |
| `ma_cross_context__dist_low_w2` | 2.01 ✅ |
| `ma_cross_context__dist_high_w1` | 1.90 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.70 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.38 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry__dist_lag5` | 1.27 ✅ |
| `ma_geometry__dist_acc` | 1.22 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01594, top_mi=0.0328, max_vif=5.07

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
