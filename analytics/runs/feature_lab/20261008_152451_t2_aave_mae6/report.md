# Feature Lab: t2_aave_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.00930 | 0.0172 |
| 2 | `ma_cross_context__adx_14` | 0.00815 | 0.0159 |
| 3 | `ma_geometry__efficiency_20` | 0.00792 | 0.0000 |
| 4 | `ma_geometry__dist` | 0.00764 | 0.0000 |
| 5 | `ma_cross_context__di_plus` | 0.00702 | 0.0000 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00540 | 0.0409 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00398 | 0.0008 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00380 | 0.0000 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00280 | 0.0452 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00230 | 0.0946 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00216 | 0.0253 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00199 | 0.0030 |
| 13 | `ma_geometry__slope_short_streak` | 0.00186 | 0.0000 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00129 | 0.0039 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.82 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.38 ✅ |
| `ma_cross_context__dist_high_w1` | 2.19 ✅ |
| `ma_cross_context__di_plus` | 2.03 ✅ |
| `ma_cross_context__dist_high_w2` | 1.92 ✅ |
| `ma_geometry__slope_short_streak` | 1.78 ✅ |
| `ma_cross_context__adx_14` | 1.71 ✅ |
| `ma_cross_context__vol_rank_200` | 1.67 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.47 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.45 ✅ |
| `ma_cross_context__dist_low_m1` | 1.43 ✅ |
| `ma_cross_context__cusum_net_f` | 1.20 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00930, top_mi=0.0946, max_vif=2.82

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
