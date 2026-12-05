# Feature Lab: pp_dot_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02817 | 0.0095 |
| 2 | `ma_cross_context__atr_change_10` | 0.02237 | 0.0453 |
| 3 | `ma_geometry__approach_gap` | 0.01860 | 0.0100 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01144 | 0.0184 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00945 | 0.0168 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00935 | 0.0035 |
| 7 | `ma_geometry__dist_std_20` | 0.00930 | 0.0000 |
| 8 | `ma_cross_context__di_plus` | 0.00819 | 0.0420 |
| 9 | `ma_geometry__dist` | 0.00679 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00669 | 0.0049 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00558 | 0.0100 |
| 12 | `ma_geometry__dist_z_50` | 0.00333 | 0.0037 |
| 13 | `ma_cross_context__range_w1` | 0.00293 | 0.0112 |
| 14 | `ma_cross_context__expansion_age` | 0.00276 | 0.0945 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.51 ✅ |
| `ma_cross_context__di_plus` | 2.05 ✅ |
| `ma_geometry__dist_z_50` | 1.90 ✅ |
| `ma_cross_context__range_w1` | 1.79 ✅ |
| `ma_cross_context__atr_change_10` | 1.74 ✅ |
| `ma_cross_context__vol_rank_200` | 1.70 ✅ |
| `ma_geometry__dist_std_20` | 1.68 ✅ |
| `ma_cross_context__dist_low_m1` | 1.65 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.44 ✅ |
| `ma_cross_context__adx_slope_5` | 1.38 ✅ |
| `ma_cross_context__expansion_age` | 1.36 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.25 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02817, top_mi=0.0945, max_vif=2.51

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
