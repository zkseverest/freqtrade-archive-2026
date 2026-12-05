# Feature Lab: fn_AAVE_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01466 | 0.0371 |
| 2 | `ma_cross_context__adx_14` | 0.01284 | 0.0016 |
| 3 | `ma_geometry__lower_wick` | 0.00761 | 0.0077 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00515 | 0.0074 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00422 | 0.0231 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00371 | 0.0215 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00323 | 0.0425 |
| 8 | `ma_cross_context__adx_28` | 0.00275 | 0.0060 |
| 9 | `ma_geometry__dist_std_20` | 0.00268 | 0.0000 |
| 10 | `ma_cross_context__atr_change_10` | 0.00179 | 0.0144 |
| 11 | `ma_cross_context__cusum_net_f` | 0.00170 | 0.0009 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00160 | 0.0228 |
| 13 | `ma_geometry__n_cross_50` | 0.00159 | 0.0326 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00145 | 0.0008 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_28` | 3.33 ✅ |
| `ma_geometry_ext__ribbon_width` | 3.28 ✅ |
| `ma_cross_context__adx_14` | 2.64 ✅ |
| `ma_cross_context__dist_high_w2` | 2.07 ✅ |
| `ma_geometry__dist_std_20` | 1.94 ✅ |
| `ma_cross_context__atr_change_10` | 1.73 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.72 ✅ |
| `ma_cross_context__vol_rank_200` | 1.70 ✅ |
| `ma_geometry__n_cross_50` | 1.48 ✅ |
| `ma_cross_context__cusum_net_s` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.34 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_geometry__lower_wick` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01466, top_mi=0.0425, max_vif=3.33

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
