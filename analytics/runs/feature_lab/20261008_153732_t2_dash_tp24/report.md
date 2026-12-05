# Feature Lab: t2_dash_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.01479 | 0.0040 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01331 | 0.0162 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00850 | 0.0040 |
| 4 | `ma_cross_context__di_plus` | 0.00674 | 0.0196 |
| 5 | `ma_geometry__bar_range` | 0.00583 | 0.0171 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00509 | 0.0093 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00494 | 0.0343 |
| 8 | `ma_geometry__upper_wick` | 0.00439 | 0.0000 |
| 9 | `ma_cross_context__parkinson_20` | 0.00426 | 0.0000 |
| 10 | `ma_cross_context__squeeze_age` | 0.00379 | 0.0539 |
| 11 | `ma_geometry_ext__short_vs_mid` | 0.00356 | 0.0042 |
| 12 | `ma_geometry__n_cross_50` | 0.00347 | 0.0641 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00292 | 0.0053 |
| 14 | `ma_cross_context__di_minus` | 0.00289 | 0.0154 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 2.48 ✅ |
| `ma_cross_context__di_minus` | 2.32 ✅ |
| `ma_geometry_ext__short_vs_mid` | 2.26 ✅ |
| `ma_cross_context__vol_rank_200` | 1.81 ✅ |
| `ma_geometry__bar_range` | 1.80 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.53 ✅ |
| `ma_geometry__lower_wick` | 1.46 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.35 ✅ |
| `ma_cross_context__squeeze_age` | 1.34 ✅ |
| `ma_cross_context__parkinson_20` | 1.32 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_cross_context__dist_low_w2` | 1.23 ✅ |
| `ma_geometry__n_cross_50` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01479, top_mi=0.0641, max_vif=2.48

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
