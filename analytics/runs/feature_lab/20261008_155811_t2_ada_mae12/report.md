# Feature Lab: t2_ada_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02586 | 0.0147 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01935 | 0.0382 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01078 | 0.0000 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00890 | 0.0494 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00805 | 0.0476 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00701 | 0.0762 |
| 7 | `ma_geometry__upper_wick` | 0.00492 | 0.0076 |
| 8 | `ma_geometry__bar_range` | 0.00450 | 0.0261 |
| 9 | `ma_geometry__dist_lag5` | 0.00357 | 0.0498 |
| 10 | `ma_cross_context__squeeze_age` | 0.00337 | 0.0061 |
| 11 | `ma_geometry_ext__short_vs_mid` | 0.00314 | 0.0355 |
| 12 | `ma_geometry__n_cross_100` | 0.00255 | 0.0308 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00133 | 0.0555 |
| 14 | `ma_geometry__slope_long_10` | 0.00099 | 0.0401 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 8.48 ⚠️ |
| `ma_geometry__dist_lag5` | 6.58 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 3.12 ✅ |
| `ma_cross_context__vol_rank_200` | 2.60 ✅ |
| `ma_geometry__slope_long_10` | 2.19 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.70 ✅ |
| `ma_cross_context__squeeze_age` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_cross_context__cusum_net_f` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.20 ✅ |
| `ma_cross_context__dist_low_w2` | 1.15 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |
| `ma_geometry__n_cross_100` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02586, top_mi=0.0762, max_vif=8.48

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
