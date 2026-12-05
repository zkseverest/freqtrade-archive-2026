# Feature Lab: t2_fil_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_m1` | 0.02429 | 0.0509 |
| 2 | `ma_cross_context__parkinson_20` | 0.01971 | 0.0571 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01346 | 0.0133 |
| 4 | `ma_cross_context__bb_width_20` | 0.01069 | 0.0478 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00739 | 0.0031 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00568 | 0.0062 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00443 | 0.0046 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00394 | 0.0280 |
| 9 | `ma_geometry__slope_long_20` | 0.00391 | 0.0594 |
| 10 | `ma_geometry__slope_short_streak` | 0.00318 | 0.0000 |
| 11 | `ma_cross_context__di_minus` | 0.00205 | 0.0274 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00172 | 0.0352 |
| 13 | `ma_cross_context__adx_14` | 0.00162 | 0.0299 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00159 | 0.0045 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 4.76 ✅ |
| `ma_cross_context__bb_width_20` | 4.60 ✅ |
| `ma_geometry__slope_long_20` | 3.14 ✅ |
| `ma_cross_context__dist_low_m1` | 2.77 ✅ |
| `ma_cross_context__pos_in_m1` | 2.76 ✅ |
| `ma_geometry__slope_short_streak` | 2.75 ✅ |
| `ma_cross_context__dist_high_w2` | 2.14 ✅ |
| `ma_cross_context__vol_rank_200` | 2.13 ✅ |
| `ma_cross_context__dist_low_w2` | 2.02 ✅ |
| `ma_cross_context__adx_14` | 1.86 ✅ |
| `ma_cross_context__di_minus` | 1.75 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.65 ✅ |
| `ma_cross_context__cusum_net_s` | 1.59 ✅ |
| `ma_cross_context__adx_slope_5` | 1.59 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02429, top_mi=0.0594, max_vif=4.76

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
