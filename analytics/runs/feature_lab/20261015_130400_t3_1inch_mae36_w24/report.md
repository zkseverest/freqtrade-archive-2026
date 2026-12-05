# Feature Lab: t3_1inch_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.04441 | 0.0000 |
| 2 | `ma_cross_context__cusum_fill_neg_f` | 0.00974 | 0.0065 |
| 3 | `ma_cross_context__cusum_flips_96` | 0.00498 | 0.0201 |
| 4 | `ma_cross_context__cusum_dir_agree` | 0.00424 | 0.0035 |
| 5 | `ma_geometry__upper_wick` | 0.00419 | 0.0306 |
| 6 | `ma_geometry__bar_range` | 0.00361 | 0.0000 |
| 7 | `ma_geometry__body_to_range` | 0.00250 | 0.0000 |
| 8 | `ma_cross_context__expansion_age` | 0.00227 | 0.0129 |
| 9 | `ma_geometry__approach_gap` | 0.00211 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00134 | 0.0460 |
| 11 | `ma_geometry__dist_pct` | 0.00133 | 0.0425 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00082 | 0.0023 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00047 | 0.0065 |
| 14 | `ma_cross_context__di_agree_dir` | 0.00005 | 0.0271 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 2.17 ✅ |
| `ma_geometry__body_to_range` | 1.70 ✅ |
| `ma_geometry__upper_wick` | 1.68 ✅ |
| `ma_geometry__dist_pct` | 1.49 ✅ |
| `ma_cross_context__dist_low_w1` | 1.46 ✅ |
| `ma_cross_context__parkinson_20` | 1.33 ✅ |
| `ma_cross_context__expansion_age` | 1.32 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.28 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.28 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.21 ✅ |
| `ma_cross_context__adx_slope_5` | 1.17 ✅ |
| `ma_cross_context__di_agree_dir` | 1.08 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04441, top_mi=0.0460, max_vif=2.17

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
