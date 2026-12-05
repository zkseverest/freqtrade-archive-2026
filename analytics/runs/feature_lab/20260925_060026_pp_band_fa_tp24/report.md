# Feature Lab: pp_band_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01459 | 0.0071 |
| 2 | `ma_geometry__slope_short_10` | 0.01297 | 0.0088 |
| 3 | `ma_geometry__dist_max_20` | 0.00652 | 0.0222 |
| 4 | `ma_cross_context__pos_in_w2` | 0.00617 | 0.0180 |
| 5 | `ma_cross_context__squeeze_age` | 0.00587 | 0.0036 |
| 6 | `ma_geometry__body` | 0.00586 | 0.0000 |
| 7 | `ma_geometry_ext__ma_long_env_pos` | 0.00507 | 0.0086 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00463 | 0.0222 |
| 9 | `ma_geometry__efficiency_20` | 0.00461 | 0.0063 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00434 | 0.0083 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00400 | 0.0000 |
| 12 | `ma_cross_context__natr_14` | 0.00355 | 0.0004 |
| 13 | `ma_geometry_ext__mid_vs_long` | 0.00258 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 6.65 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.59 ⚠️ |
| `ma_cross_context__natr_14` | 6.30 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 3.98 ✅ |
| `ma_geometry__dist_max_20` | 3.82 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.47 ✅ |
| `ma_geometry__body` | 2.46 ✅ |
| `ma_cross_context__pos_in_w2` | 2.12 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.76 ✅ |
| `ma_geometry__slope_short_10` | 1.33 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.29 ✅ |
| `ma_cross_context__squeeze_age` | 1.27 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01459, top_mi=0.0222, max_vif=6.65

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

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
