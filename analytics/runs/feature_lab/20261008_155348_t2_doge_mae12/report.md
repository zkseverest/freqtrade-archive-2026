# Feature Lab: t2_doge_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.03019 | 0.0064 |
| 2 | `ma_cross_context__parkinson_20` | 0.02649 | 0.0209 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.00965 | 0.0000 |
| 4 | `ma_cross_context__range_w1` | 0.00903 | 0.0632 |
| 5 | `ma_geometry__body` | 0.00867 | 0.0758 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00684 | 0.0120 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00666 | 0.0498 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00584 | 0.0631 |
| 9 | `ma_geometry__slope_long_20` | 0.00553 | 0.0720 |
| 10 | `ma_cross_context__squeeze_age` | 0.00516 | 0.0261 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00515 | 0.0137 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00436 | 0.0507 |
| 13 | `ma_geometry__lower_wick` | 0.00390 | 0.0000 |
| 14 | `ma_geometry__slope_short_streak` | 0.00332 | 0.0205 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.02 ✅ |
| `ma_geometry__slope_long_20` | 2.47 ✅ |
| `ma_cross_context__vol_x_adx` | 2.36 ✅ |
| `ma_geometry__slope_short_streak` | 2.22 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.85 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.63 ✅ |
| `ma_cross_context__range_w1` | 1.53 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.40 ✅ |
| `ma_cross_context__squeeze_age` | 1.40 ✅ |
| `ma_geometry__body` | 1.27 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03019, top_mi=0.0758, max_vif=3.02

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
