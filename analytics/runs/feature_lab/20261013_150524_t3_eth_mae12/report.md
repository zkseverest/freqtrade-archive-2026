# Feature Lab: t3_eth_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01586 | 0.0160 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.01410 | 0.0065 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01325 | 0.0278 |
| 4 | `ma_geometry_ext__xlong_slope_20` | 0.01313 | 0.0895 |
| 5 | `ma_cross_context__atr_change_10` | 0.01241 | 0.0338 |
| 6 | `ma_geometry__approach_gap` | 0.00786 | 0.0000 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00677 | 0.0102 |
| 8 | `ma_cross_context__parkinson_20` | 0.00677 | 0.0135 |
| 9 | `ma_geometry__body` | 0.00644 | 0.0123 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00640 | 0.0106 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00623 | 0.0000 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00568 | 0.0262 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00529 | 0.0000 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00524 | 0.0177 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_change_10` | 3.15 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.00 ✅ |
| `ma_cross_context__dist_high_w2` | 2.96 ✅ |
| `ma_cross_context__vol_rank_200` | 2.82 ✅ |
| `ma_cross_context__vol_x_adx` | 2.40 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.71 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.64 ✅ |
| `ma_geometry__body` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.32 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01586, top_mi=0.0895, max_vif=3.15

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
