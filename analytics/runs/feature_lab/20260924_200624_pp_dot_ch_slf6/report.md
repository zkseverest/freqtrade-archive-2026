# Feature Lab: pp_dot_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_change_1` | 0.05555 | 0.0195 |
| 2 | `ma_geometry__approach_gap` | 0.04749 | 0.0100 |
| 3 | `ma_geometry__dist_acc` | 0.02574 | 0.0094 |
| 4 | `ma_cross_context__cusum_net_s` | 0.01468 | 0.0294 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.01412 | 0.0115 |
| 6 | `ma_cross_context__range_w1` | 0.01243 | 0.0082 |
| 7 | `ma_cross_context__di_plus` | 0.01218 | 0.0069 |
| 8 | `ma_geometry__dist_lag5` | 0.01002 | 0.0000 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00933 | 0.0016 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00797 | 0.0283 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00634 | 0.0104 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00553 | 0.0058 |
| 13 | `ma_geometry__prev_state_len` | 0.00546 | 0.0068 |
| 14 | `ma_geometry__dist` | 0.00534 | 0.0142 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.28 ✅ |
| `ma_geometry__dist` | 3.17 ✅ |
| `ma_cross_context__di_plus` | 2.66 ✅ |
| `ma_cross_context__cusum_net_s` | 1.53 ✅ |
| `ma_cross_context__dist_high_w2` | 1.51 ✅ |
| `ma_geometry__dist_acc` | 1.44 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_cross_context__range_w1` | 1.40 ✅ |
| `ma_cross_context__dist_low_m1` | 1.39 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.35 ✅ |
| `ma_geometry__approach_gap` | 1.22 ✅ |
| `ma_geometry__prev_state_len` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05555, top_mi=0.0294, max_vif=3.28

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
