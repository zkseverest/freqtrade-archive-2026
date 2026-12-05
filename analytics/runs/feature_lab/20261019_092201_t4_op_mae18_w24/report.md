# Feature Lab: t4_op_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20250101`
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
| 1 | `ma_cross_context__adx_14` | 0.04795 | 0.0003 |
| 2 | `ma_cross_context__adx_rank_200` | 0.03505 | 0.0416 |
| 3 | `ma_cross_context__dist_high_w2` | 0.02441 | 0.0253 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.02147 | 0.0000 |
| 5 | `ma_geometry__lower_wick` | 0.00983 | 0.0751 |
| 6 | `ma_geometry__efficiency_20` | 0.00798 | 0.0676 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00672 | 0.0608 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00655 | 0.0458 |
| 9 | `ma_cross_context__parkinson_20` | 0.00626 | 0.0505 |
| 10 | `ma_geometry__n_cross_50` | 0.00622 | 0.0330 |
| 11 | `ma_cross_context__atr_change_10` | 0.00524 | 0.0657 |
| 12 | `ma_geometry__n_cross_100` | 0.00491 | 0.0000 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00464 | 0.0060 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00376 | 0.0742 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_rank_200` | 3.57 ✅ |
| `ma_cross_context__adx_14` | 3.42 ✅ |
| `ma_geometry__n_cross_100` | 3.01 ✅ |
| `ma_geometry__n_cross_50` | 2.98 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.54 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.53 ✅ |
| `ma_cross_context__atr_change_10` | 1.44 ✅ |
| `ma_cross_context__dist_high_w2` | 1.37 ✅ |
| `ma_geometry__efficiency_20` | 1.36 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.34 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.17 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04795, top_mi=0.0751, max_vif=3.57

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
