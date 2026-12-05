# Feature Lab: t3_eth_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.02940 | 0.0579 |
| 2 | `ma_cross_context__parkinson_20` | 0.02425 | 0.0613 |
| 3 | `ma_cross_context__vol_rank_200` | 0.02208 | 0.0042 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.01835 | 0.0035 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.01443 | 0.0320 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.01184 | 0.0277 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00717 | 0.0819 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00694 | 0.0141 |
| 9 | `ma_geometry__dist_lag5` | 0.00649 | 0.0090 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00531 | 0.0374 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00520 | 0.0240 |
| 12 | `ma_geometry__upper_wick` | 0.00465 | 0.0147 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00437 | 0.0786 |
| 14 | `ma_geometry__body` | 0.00403 | 0.0005 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 4.49 ✅ |
| `ma_geometry_ext__curv_short_5` | 4.11 ✅ |
| `ma_cross_context__dist_high_w2` | 4.09 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.94 ✅ |
| `ma_geometry__body` | 3.49 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.79 ✅ |
| `ma_cross_context__dist_high_w1` | 2.60 ✅ |
| `ma_cross_context__vol_rank_200` | 2.02 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.72 ✅ |
| `ma_geometry__upper_wick` | 1.63 ✅ |
| `ma_cross_context__parkinson_20` | 1.61 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.44 ✅ |
| `ma_cross_context__adx_slope_5` | 1.41 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02940, top_mi=0.0819, max_vif=4.49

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
