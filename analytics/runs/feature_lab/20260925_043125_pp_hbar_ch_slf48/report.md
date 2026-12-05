# Feature Lab: pp_hbar_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.04179 | 0.0283 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.02318 | 0.0188 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01453 | 0.0173 |
| 4 | `ma_geometry__upper_wick` | 0.01060 | 0.0599 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.01004 | 0.0215 |
| 6 | `ma_cross_context__dist_low_m1` | 0.01000 | 0.0338 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00925 | 0.0750 |
| 8 | `ma_cross_context__expansion_age` | 0.00859 | 0.0559 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00800 | 0.0354 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00708 | 0.0507 |
| 11 | `ma_cross_context__atr_change_10` | 0.00568 | 0.0000 |
| 12 | `ma_geometry__dist_max_20` | 0.00351 | 0.0000 |
| 13 | `ma_geometry__dist_lag5` | 0.00263 | 0.0279 |
| 14 | `ma_geometry__dist_std_20` | 0.00186 | 0.0694 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 5.98 ⚠️ |
| `ma_geometry__dist_lag5` | 4.66 ✅ |
| `ma_cross_context__dist_high_w1` | 4.10 ✅ |
| `ma_cross_context__atr_change_10` | 3.41 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.15 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.80 ✅ |
| `ma_geometry__dist_std_20` | 2.62 ✅ |
| `ma_cross_context__vol_rank_200` | 2.54 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.46 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.35 ✅ |
| `ma_cross_context__dist_low_m1` | 2.07 ✅ |
| `ma_cross_context__expansion_age` | 1.46 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04179, top_mi=0.0750, max_vif=5.98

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
