# Feature Lab: t2_qtum_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_28` | 0.00943 | 0.0259 |
| 2 | `ma_geometry__upper_wick` | 0.00829 | 0.0281 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00800 | 0.1315 |
| 4 | `ma_geometry__dist_z_50` | 0.00798 | 0.0110 |
| 5 | `ma_geometry_ext__dist_reg_slope_10` | 0.00402 | 0.0207 |
| 6 | `ma_cross_context__atr_change_10` | 0.00352 | 0.0206 |
| 7 | `ma_geometry__dist_std_20` | 0.00351 | 0.0305 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00343 | 0.0517 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00341 | 0.0070 |
| 10 | `ma_cross_context__range_w1` | 0.00309 | 0.0206 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00303 | 0.0306 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00262 | 0.0424 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00258 | 0.0407 |
| 14 | `ma_geometry__n_cross_100` | 0.00204 | 0.0107 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 5.80 ⚠️ |
| `ma_geometry__dist_z_50` | 4.30 ✅ |
| `ma_cross_context__range_w1` | 4.02 ✅ |
| `ma_cross_context__dist_low_w1` | 3.29 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.97 ✅ |
| `ma_geometry__dist_std_20` | 1.92 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.68 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.66 ✅ |
| `ma_cross_context__dist_high_m1` | 1.64 ✅ |
| `ma_cross_context__adx_28` | 1.59 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.56 ✅ |
| `ma_cross_context__atr_change_10` | 1.53 ✅ |
| `ma_geometry__n_cross_100` | 1.07 ✅ |
| `ma_geometry__upper_wick` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00943, top_mi=0.1315, max_vif=5.80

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
