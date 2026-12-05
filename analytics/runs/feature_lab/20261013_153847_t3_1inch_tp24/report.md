# Feature Lab: t3_1inch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__prev_state_len` | 0.01396 | 0.0220 |
| 2 | `ma_geometry__efficiency_20` | 0.01341 | 0.0000 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01237 | 0.0247 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00717 | 0.0031 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00713 | 0.0155 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00487 | 0.0074 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.00400 | 0.0047 |
| 8 | `ma_geometry__dist_pct` | 0.00370 | 0.0159 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00336 | 0.0082 |
| 10 | `ma_geometry__slope_long_10` | 0.00336 | 0.0085 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00318 | 0.0152 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00313 | 0.0025 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00295 | 0.0099 |
| 14 | `ma_cross_context__adx_change_1` | 0.00265 | 0.0139 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 9.53 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 7.53 ⚠️ |
| `ma_cross_context__range_m1_over_w1` | 6.28 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 5.90 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.13 ✅ |
| `ma_cross_context__dist_high_w1` | 3.08 ✅ |
| `ma_geometry__dist_pct` | 2.38 ✅ |
| `ma_geometry__slope_long_10` | 2.00 ✅ |
| `ma_cross_context__dist_low_w2` | 1.56 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.37 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.26 ✅ |
| `ma_cross_context__adx_change_1` | 1.20 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__prev_state_len` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01396, top_mi=0.0247, max_vif=9.53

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
