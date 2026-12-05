# Feature Lab: pp_iota_ch_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.10762 | 0.0846 |
| 2 | `ma_cross_context__parkinson_20` | 0.02198 | 0.0469 |
| 3 | `ma_cross_context__di_minus` | 0.01411 | 0.0032 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01349 | 0.0461 |
| 5 | `ma_geometry__efficiency_20` | 0.01299 | 0.0000 |
| 6 | `ma_cross_context__dist_low_m1` | 0.01082 | 0.0183 |
| 7 | `ma_geometry__upper_wick` | 0.01075 | 0.0454 |
| 8 | `ma_geometry__dist_lag5` | 0.00718 | 0.0000 |
| 9 | `ma_geometry__slope_short_streak` | 0.00617 | 0.0523 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00550 | 0.0100 |
| 11 | `ma_geometry__dist_min_20` | 0.00509 | 0.0111 |
| 12 | `ma_geometry__dist` | 0.00474 | 0.0000 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00471 | 0.0203 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00408 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 8.75 ⚠️ |
| `ma_cross_context__dist_low_m1` | 6.77 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 6.39 ⚠️ |
| `ma_geometry__dist_min_20` | 5.83 ⚠️ |
| `ma_geometry__slope_short_streak` | 4.74 ✅ |
| `ma_cross_context__di_minus` | 4.46 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.35 ✅ |
| `ma_geometry__dist` | 4.03 ✅ |
| `ma_cross_context__vol_rank_200` | 1.93 ✅ |
| `ma_cross_context__parkinson_20` | 1.53 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.30 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.28 ✅ |
| `ma_geometry__upper_wick` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.10762, top_mi=0.0846, max_vif=8.75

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
