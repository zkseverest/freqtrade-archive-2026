# Feature Lab: t3_1000shib_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.08099 | 0.0423 |
| 2 | `ma_cross_context__vol_rank_200` | 0.03909 | 0.0225 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01196 | 0.0281 |
| 4 | `ma_cross_context__parkinson_20` | 0.01147 | 0.0345 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.00817 | 0.0069 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00656 | 0.0015 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00513 | 0.0180 |
| 8 | `ma_cross_context__squeeze_age` | 0.00399 | 0.0534 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00397 | 0.0049 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00347 | 0.0353 |
| 11 | `ma_geometry__dist_pct` | 0.00330 | 0.0248 |
| 12 | `ma_geometry_ext__ma_long_env_pos` | 0.00308 | 0.0066 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00271 | 0.0569 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00259 | 0.0175 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.33 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.40 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 4.17 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.72 ✅ |
| `ma_cross_context__vol_rank_200` | 2.31 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.27 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.08 ✅ |
| `ma_geometry__dist_pct` | 1.79 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.63 ✅ |
| `ma_cross_context__dist_low_m1` | 1.61 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 1.60 ✅ |
| `ma_cross_context__squeeze_age` | 1.57 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.44 ✅ |
| `ma_cross_context__adx_slope_5` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.08099, top_mi=0.0569, max_vif=9.33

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
