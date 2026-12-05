# Feature Lab: t3_1inch_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__dist_max_20` | 0.01148 | 0.0061 |
| 2 | `ma_cross_context__dist_low_w2` | 0.00917 | 0.0263 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00591 | 0.0267 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00539 | 0.0025 |
| 5 | `ma_cross_context__squeeze_age` | 0.00295 | 0.0332 |
| 6 | `ma_geometry__approach_gap` | 0.00213 | 0.0304 |
| 7 | `ma_cross_context__gap_high_w1_m1` | 0.00194 | 0.0940 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00178 | 0.0105 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00069 | 0.0139 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00066 | 0.0247 |
| 11 | `ma_geometry__efficiency_20` | 0.00050 | 0.0000 |
| 12 | `ma_cross_context__cusum_last_sign_s` | 0.00044 | 0.0013 |
| 13 | `ma_cross_context__range_w1` | 0.00037 | 0.0283 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00036 | 0.0285 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.05 ⚠️ |
| `ma_cross_context__pos_in_w1` | 3.42 ✅ |
| `ma_geometry__dist_max_20` | 2.52 ✅ |
| `ma_cross_context__dist_high_w2` | 2.06 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.65 ✅ |
| `ma_cross_context__dist_low_w2` | 1.55 ✅ |
| `ma_cross_context__range_w1` | 1.47 ✅ |
| `ma_cross_context__adx_slope_5` | 1.23 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.13 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.11 ✅ |
| `ma_cross_context__squeeze_age` | 1.11 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01148, top_mi=0.0940, max_vif=5.05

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
