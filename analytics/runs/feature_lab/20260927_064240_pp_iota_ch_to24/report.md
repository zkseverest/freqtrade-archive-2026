# Feature Lab: pp_iota_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.06517 | 0.0623 |
| 2 | `ma_cross_context__parkinson_20` | 0.04992 | 0.0506 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01091 | 0.0074 |
| 4 | `ma_geometry__slope_short_streak` | 0.00741 | 0.0000 |
| 5 | `ma_geometry_ext__curv_short_5` | 0.00691 | 0.0228 |
| 6 | `ma_geometry__slope_long_3` | 0.00625 | 0.0000 |
| 7 | `ma_geometry__approach_gap` | 0.00604 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00604 | 0.0143 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00568 | 0.0041 |
| 10 | `ma_cross_context__cusum_net_f` | 0.00485 | 0.0364 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00377 | 0.0149 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00350 | 0.0217 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00327 | 0.0237 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.72 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.18 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.45 ✅ |
| `ma_cross_context__cusum_net_f` | 3.16 ✅ |
| `ma_cross_context__dist_low_w1` | 3.07 ✅ |
| `ma_geometry__slope_long_3` | 2.87 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 2.85 ✅ |
| `ma_geometry__slope_short_streak` | 2.45 ✅ |
| `ma_cross_context__vol_rank_200` | 1.56 ✅ |
| `ma_cross_context__parkinson_20` | 1.44 ✅ |
| `ma_geometry__approach_gap` | 1.25 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.19 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.06517, top_mi=0.0623, max_vif=4.72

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

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
