# Feature Lab: t3_btc_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.04421 | 0.0179 |
| 2 | `ma_geometry__dist_max_20` | 0.01446 | 0.0000 |
| 3 | `ma_cross_context__cusum_bars_since_s` | 0.01290 | 0.0068 |
| 4 | `ma_geometry__dist_acc` | 0.01059 | 0.0165 |
| 5 | `ma_cross_context__squeeze_age` | 0.01040 | 0.0068 |
| 6 | `ma_geometry__upper_wick` | 0.00987 | 0.0000 |
| 7 | `ma_geometry__bar_range` | 0.00900 | 0.0586 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00645 | 0.0066 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00430 | 0.0000 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00414 | 0.0171 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00410 | 0.0644 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00387 | 0.0354 |
| 13 | `ma_cross_context__di_minus` | 0.00303 | 0.0028 |
| 14 | `ma_geometry__body` | 0.00162 | 0.0144 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 2.91 ✅ |
| `ma_cross_context__vol_rank_200` | 2.70 ✅ |
| `ma_geometry__dist_acc` | 2.65 ✅ |
| `ma_cross_context__vol_x_adx` | 2.03 ✅ |
| `ma_cross_context__di_minus` | 1.99 ✅ |
| `ma_cross_context__parkinson_20` | 1.53 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.44 ✅ |
| `ma_geometry__dist_max_20` | 1.41 ✅ |
| `ma_geometry__upper_wick` | 1.30 ✅ |
| `ma_cross_context__squeeze_age` | 1.27 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04421, top_mi=0.0644, max_vif=2.91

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
