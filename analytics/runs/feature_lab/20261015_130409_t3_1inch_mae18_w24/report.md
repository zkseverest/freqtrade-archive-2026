# Feature Lab: t3_1inch_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.09506 | 0.0197 |
| 2 | `ma_cross_context__vol_x_adx` | 0.02549 | 0.0328 |
| 3 | `ma_geometry__upper_wick` | 0.00861 | 0.0071 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00759 | 0.0313 |
| 5 | `ma_geometry__slope_long_10` | 0.00700 | 0.0147 |
| 6 | `ma_cross_context__di_plus` | 0.00653 | 0.0111 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00584 | 0.0017 |
| 8 | `ma_geometry__approach_gap` | 0.00581 | 0.0000 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00552 | 0.0757 |
| 10 | `ma_cross_context__di_ratio` | 0.00527 | 0.0350 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00490 | 0.0059 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00478 | 0.0418 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00447 | 0.0600 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00359 | 0.0058 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 7.43 ⚠️ |
| `ma_cross_context__di_plus` | 5.87 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 5.60 ⚠️ |
| `ma_cross_context__dist_high_w1` | 1.71 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.61 ✅ |
| `ma_geometry__slope_long_10` | 1.59 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.56 ✅ |
| `ma_cross_context__vol_x_adx` | 1.53 ✅ |
| `ma_cross_context__cusum_net_f` | 1.30 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.29 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.09506, top_mi=0.0757, max_vif=7.43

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

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
