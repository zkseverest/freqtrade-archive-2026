# Feature Lab: t3_bnb_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.01446 | 0.0023 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.00881 | 0.0011 |
| 3 | `ma_cross_context__atr_change_10` | 0.00861 | 0.0768 |
| 4 | `ma_geometry__lower_wick` | 0.00714 | 0.0011 |
| 5 | `ma_geometry__upper_wick` | 0.00672 | 0.0000 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00584 | 0.0001 |
| 7 | `ma_geometry__n_cross_100` | 0.00574 | 0.0186 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00522 | 0.0214 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00451 | 0.0721 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00415 | 0.0556 |
| 11 | `ma_geometry__dist_max_20` | 0.00148 | 0.0364 |
| 12 | `ma_cross_context__dist_high_w2` | 0.00116 | 0.0320 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00114 | 0.0534 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00079 | 0.0364 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 4.31 ✅ |
| `ma_cross_context__adx_rank_200` | 2.67 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.64 ✅ |
| `ma_geometry__dist_max_20` | 1.63 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.58 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.57 ✅ |
| `ma_cross_context__atr_change_10` | 1.53 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.48 ✅ |
| `ma_cross_context__dist_high_w2` | 1.32 ✅ |
| `ma_geometry__n_cross_100` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01446, top_mi=0.0768, max_vif=4.31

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
