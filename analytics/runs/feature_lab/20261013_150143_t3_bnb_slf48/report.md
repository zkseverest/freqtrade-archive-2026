# Feature Lab: t3_bnb_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02501 | 0.0000 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01451 | 0.0325 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01429 | 0.0150 |
| 4 | `ma_cross_context__atr_change_10` | 0.01107 | 0.0298 |
| 5 | `ma_geometry__bar_range` | 0.00833 | 0.0453 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00731 | 0.0041 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00585 | 0.0193 |
| 8 | `ma_geometry__approach_gap` | 0.00439 | 0.0053 |
| 9 | `ma_geometry_ext__short_vs_mid` | 0.00390 | 0.0000 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00288 | 0.0462 |
| 11 | `ma_geometry__dist_std_20` | 0.00287 | 0.0000 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00274 | 0.0198 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00229 | 0.0313 |
| 14 | `ma_cross_context__adx_14` | 0.00190 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.85 ✅ |
| `ma_cross_context__adx_rank_200` | 3.15 ✅ |
| `ma_cross_context__vol_rank_200` | 2.66 ✅ |
| `ma_cross_context__atr_change_10` | 1.79 ✅ |
| `ma_geometry_ext__short_vs_mid` | 1.72 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.69 ✅ |
| `ma_cross_context__parkinson_20` | 1.68 ✅ |
| `ma_geometry__dist_std_20` | 1.64 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.54 ✅ |
| `ma_geometry__approach_gap` | 1.52 ✅ |
| `ma_geometry__bar_range` | 1.49 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02501, top_mi=0.0462, max_vif=3.85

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
