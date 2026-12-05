# Feature Lab: t3_xrp_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03674 | 0.0087 |
| 2 | `ma_geometry__lower_wick` | 0.02979 | 0.0138 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01665 | 0.0200 |
| 4 | `ma_cross_context__atr_change_10` | 0.01389 | 0.0149 |
| 5 | `ma_geometry__approach_gap` | 0.00701 | 0.0007 |
| 6 | `ma_geometry__body_to_range` | 0.00369 | 0.0185 |
| 7 | `ma_cross_context__pos_in_w2` | 0.00301 | 0.0144 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00255 | 0.0012 |
| 9 | `ma_cross_context__squeeze_age` | 0.00212 | 0.0100 |
| 10 | `ma_geometry__efficiency_20` | 0.00166 | 0.0170 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00161 | 0.0092 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00128 | 0.0034 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00120 | 0.0191 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00105 | 0.0193 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.32 ✅ |
| `ma_cross_context__atr_change_10` | 3.03 ✅ |
| `ma_cross_context__dist_low_w2` | 3.01 ✅ |
| `ma_cross_context__pos_in_w2` | 2.36 ✅ |
| `ma_cross_context__dist_low_m1` | 1.85 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.36 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.30 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_geometry__efficiency_20` | 1.27 ✅ |
| `ma_cross_context__squeeze_age` | 1.26 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03674, top_mi=0.0200, max_vif=3.32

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
