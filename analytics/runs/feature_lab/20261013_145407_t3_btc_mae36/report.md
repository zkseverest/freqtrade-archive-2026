# Feature Lab: t3_btc_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01879 | 0.0303 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01784 | 0.0857 |
| 3 | `ma_geometry__approach_gap` | 0.01764 | 0.0000 |
| 4 | `ma_geometry__dist_std_20` | 0.01083 | 0.0000 |
| 5 | `ma_geometry__slope_long_20` | 0.00984 | 0.0122 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00559 | 0.0370 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00395 | 0.0445 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00346 | 0.0357 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00340 | 0.0629 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00324 | 0.0941 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00308 | 0.0203 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00295 | 0.0780 |
| 13 | `ma_geometry__n_cross_100` | 0.00281 | 0.0000 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00277 | 0.0469 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.83 ✅ |
| `ma_cross_context__vol_x_adx` | 2.40 ✅ |
| `ma_cross_context__dist_high_w2` | 2.32 ✅ |
| `ma_geometry__slope_long_20` | 2.26 ✅ |
| `ma_cross_context__dist_high_w1` | 2.24 ✅ |
| `ma_geometry__dist_std_20` | 1.75 ✅ |
| `ma_cross_context__dist_low_w2` | 1.59 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.48 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.35 ✅ |
| `ma_geometry__n_cross_100` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01879, top_mi=0.0941, max_vif=2.83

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
