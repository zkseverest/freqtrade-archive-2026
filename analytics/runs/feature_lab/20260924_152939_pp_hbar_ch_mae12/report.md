# Feature Lab: pp_hbar_ch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__dist_low_w1` | 0.06657 | 0.0881 |
| 2 | `ma_cross_context__pos_in_m1` | 0.05312 | 0.0350 |
| 3 | `ma_cross_context__dist_low_m1` | 0.02772 | 0.0677 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01512 | 0.0803 |
| 5 | `ma_geometry__body_to_range` | 0.01313 | 0.0000 |
| 6 | `ma_cross_context__cusum_net_s` | 0.01167 | 0.0925 |
| 7 | `ma_geometry__upper_wick` | 0.00871 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00854 | 0.0159 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00794 | 0.0000 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00675 | 0.0050 |
| 11 | `ma_geometry__dist_std_20` | 0.00557 | 0.0000 |
| 12 | `ma_geometry__bar_range` | 0.00529 | 0.0112 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00493 | 0.0000 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00472 | 0.0037 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 5.54 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.92 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.71 ✅ |
| `ma_cross_context__dist_low_w2` | 3.43 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 2.49 ✅ |
| `ma_geometry__bar_range` | 1.98 ✅ |
| `ma_cross_context__dist_low_m1` | 1.92 ✅ |
| `ma_geometry__upper_wick` | 1.84 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.70 ✅ |
| `ma_cross_context__pos_in_m1` | 1.65 ✅ |
| `ma_cross_context__adx_rank_200` | 1.62 ✅ |
| `ma_geometry__body_to_range` | 1.60 ✅ |
| `ma_cross_context__adx_slope_5` | 1.59 ✅ |
| `ma_geometry__dist_std_20` | 1.58 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06657, top_mi=0.0925, max_vif=5.54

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)
