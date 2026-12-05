# Feature Lab: t2_qtum_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01522 | 0.0052 |
| 2 | `ma_cross_context__di_minus` | 0.01462 | 0.0004 |
| 3 | `ma_geometry__slope_short_10` | 0.00754 | 0.0088 |
| 4 | `ma_cross_context__natr_14` | 0.00544 | 0.0026 |
| 5 | `ma_geometry__bar_above_long` | 0.00514 | 0.0247 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00470 | 0.0144 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00455 | 0.0099 |
| 8 | `ma_cross_context__cusum_rate_96` | 0.00429 | 0.0083 |
| 9 | `ma_geometry__dist_lag5` | 0.00420 | 0.0240 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00405 | 0.0076 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00360 | 0.0038 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00341 | 0.0057 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00302 | 0.0045 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00286 | 0.0145 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 5.23 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.13 ⚠️ |
| `ma_geometry__bar_above_long` | 3.62 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.94 ✅ |
| `ma_geometry__dist_lag5` | 2.80 ✅ |
| `ma_cross_context__di_minus` | 2.10 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.87 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.74 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.73 ✅ |
| `ma_cross_context__pos_in_m1` | 1.63 ✅ |
| `ma_cross_context__vol_x_adx` | 1.59 ✅ |
| `ma_geometry__slope_short_10` | 1.50 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.44 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01522, top_mi=0.0247, max_vif=5.23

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

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
