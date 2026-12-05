# Feature Lab: t2_ltc_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_m1` | 0.01336 | 0.0011 |
| 2 | `ma_cross_context__parkinson_20` | 0.01077 | 0.0392 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00926 | 0.0017 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00823 | 0.0013 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00699 | 0.0227 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00540 | 0.0168 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00498 | 0.0284 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00331 | 0.0182 |
| 9 | `ma_cross_context__squeeze_age` | 0.00312 | 0.0143 |
| 10 | `ma_cross_context__bars_since_low_w1` | 0.00289 | 0.0321 |
| 11 | `ma_geometry__approach_gap` | 0.00264 | 0.0000 |
| 12 | `ma_geometry__dist_lag5` | 0.00249 | 0.0000 |
| 13 | `ma_geometry__dist` | 0.00239 | 0.0000 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00236 | 0.0458 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 2.83 ✅ |
| `ma_cross_context__dist_low_m1` | 2.45 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.40 ✅ |
| `ma_geometry__dist` | 2.37 ✅ |
| `ma_cross_context__pos_in_w2` | 2.23 ✅ |
| `ma_geometry__dist_lag5` | 2.22 ✅ |
| `ma_cross_context__cusum_net_s` | 1.64 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.63 ✅ |
| `ma_cross_context__squeeze_age` | 1.54 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.42 ✅ |
| `ma_cross_context__parkinson_20` | 1.34 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.19 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01336, top_mi=0.0458, max_vif=2.83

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)
