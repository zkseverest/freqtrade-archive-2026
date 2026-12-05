# Feature Lab: pp_iota_ch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.04375 | 0.1105 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.02740 | 0.0067 |
| 3 | `ma_cross_context__parkinson_20` | 0.02559 | 0.0283 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.01180 | 0.0255 |
| 5 | `ma_geometry__approach_gap` | 0.01069 | 0.0529 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.01035 | 0.0072 |
| 7 | `ma_geometry__body` | 0.00971 | 0.0414 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00755 | 0.0148 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00687 | 0.0505 |
| 10 | `ma_geometry__slope_long_3` | 0.00578 | 0.0000 |
| 11 | `ma_geometry__dist_min_20` | 0.00549 | 0.0104 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00445 | 0.0083 |
| 13 | `ma_geometry_ext__dist_reg_r2_10` | 0.00430 | 0.0144 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00350 | 0.0352 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__approach_gap` | 2.55 ✅ |
| `ma_cross_context__dist_low_w2` | 2.46 ✅ |
| `ma_geometry__body` | 2.33 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 2.23 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.01 ✅ |
| `ma_cross_context__vol_rank_200` | 1.97 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.90 ✅ |
| `ma_geometry__slope_long_3` | 1.78 ✅ |
| `ma_geometry__dist_min_20` | 1.70 ✅ |
| `ma_cross_context__parkinson_20` | 1.53 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.48 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.47 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.35 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04375, top_mi=0.1105, max_vif=2.55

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
