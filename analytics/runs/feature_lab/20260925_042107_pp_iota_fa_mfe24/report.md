# Feature Lab: pp_iota_fa_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02182 | 0.0542 |
| 2 | `ma_geometry__dist_acc` | 0.01229 | 0.0192 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00815 | 0.0058 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00766 | 0.0370 |
| 5 | `ma_cross_context__squeeze_age` | 0.00539 | 0.0066 |
| 6 | `ma_geometry_ext__px_vs_mid` | 0.00537 | 0.0154 |
| 7 | `ma_cross_context__adx_28` | 0.00530 | 0.0022 |
| 8 | `ma_cross_context__natr_14` | 0.00390 | 0.0226 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00346 | 0.0227 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00318 | 0.0532 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00277 | 0.0192 |
| 12 | `ma_geometry_ext__mid_vs_long` | 0.00258 | 0.0082 |
| 13 | `ma_geometry__dist_lag5` | 0.00255 | 0.0099 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00215 | 0.0049 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 6.35 ⚠️ |
| `ma_geometry_ext__mid_vs_long` | 5.86 ⚠️ |
| `ma_cross_context__natr_14` | 5.73 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.55 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 4.24 ✅ |
| `ma_cross_context__cusum_net_s` | 2.09 ✅ |
| `ma_geometry__dist_acc` | 2.07 ✅ |
| `ma_cross_context__vol_rank_200` | 2.06 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.39 ✅ |
| `ma_cross_context__squeeze_age` | 1.31 ✅ |
| `ma_cross_context__cusum_net_f` | 1.31 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.25 ✅ |
| `ma_cross_context__adx_28` | 1.21 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02182, top_mi=0.0542, max_vif=6.35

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
