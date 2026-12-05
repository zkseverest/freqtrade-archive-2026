# Feature Lab: pp_hbar_ch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.04303 | 0.0129 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.01878 | 0.0369 |
| 3 | `ma_cross_context__adx_change_1` | 0.01875 | 0.0000 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.01717 | 0.0271 |
| 5 | `ma_cross_context__parkinson_20` | 0.01605 | 0.0445 |
| 6 | `ma_cross_context__pos_in_m1` | 0.01227 | 0.0202 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.01005 | 0.0030 |
| 8 | `ma_geometry__prev_state_len` | 0.00795 | 0.0000 |
| 9 | `ma_geometry__bar_range` | 0.00693 | 0.0344 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00464 | 0.0025 |
| 11 | `ma_geometry__slope_long_10` | 0.00460 | 0.0095 |
| 12 | `ma_geometry__body_to_range` | 0.00315 | 0.0000 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00280 | 0.0051 |
| 14 | `ma_geometry__dist_max_20` | 0.00274 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.87 ✅ |
| `ma_geometry__slope_long_10` | 4.03 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.93 ✅ |
| `ma_geometry__dist_max_20` | 3.76 ✅ |
| `ma_cross_context__adx_change_1` | 1.88 ✅ |
| `ma_geometry__prev_state_len` | 1.65 ✅ |
| `ma_geometry__bar_range` | 1.55 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.53 ✅ |
| `ma_cross_context__pos_in_m1` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.49 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.27 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.24 ✅ |
| `ma_geometry__body_to_range` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04303, top_mi=0.0445, max_vif=4.87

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)
