# Feature Lab: pp_bch_ch_to24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **100**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03349 | 0.0239 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01009 | 0.0022 |
| 3 | `ma_cross_context__bb_width_20` | 0.00824 | 0.0334 |
| 4 | `ma_cross_context__adx_28` | 0.00784 | 0.0130 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00770 | 0.0114 |
| 6 | `ma_cross_context__atr_change_10` | 0.00638 | 0.0049 |
| 7 | `ma_geometry__slope_long_20` | 0.00439 | 0.0035 |
| 8 | `ma_cross_context__di_minus` | 0.00388 | 0.0102 |
| 9 | `ma_geometry__dist_min_20` | 0.00380 | 0.0163 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00351 | 0.0003 |
| 11 | `ma_geometry__body` | 0.00184 | 0.0116 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00181 | 0.0156 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00170 | 0.0155 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00150 | 0.0235 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 4.58 ✅ |
| `ma_geometry__slope_long_20` | 4.32 ✅ |
| `ma_cross_context__parkinson_20` | 3.96 ✅ |
| `ma_cross_context__bb_width_20` | 3.85 ✅ |
| `ma_cross_context__vol_x_adx` | 3.39 ✅ |
| `ma_cross_context__vol_rank_200` | 3.24 ✅ |
| `ma_cross_context__di_minus` | 2.08 ✅ |
| `ma_cross_context__adx_28` | 1.87 ✅ |
| `ma_cross_context__atr_change_10` | 1.84 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.56 ✅ |
| `ma_geometry__body` | 1.56 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.55 ✅ |
| `ma_cross_context__dist_low_m1` | 1.41 ✅ |
| `ma_cross_context__cusum_net_f` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03349, top_mi=0.0334, max_vif=4.58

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
