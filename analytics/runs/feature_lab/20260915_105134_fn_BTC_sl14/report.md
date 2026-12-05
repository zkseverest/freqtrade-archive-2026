# Feature Lab: fn_BTC_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03024 | 0.0672 |
| 2 | `ma_cross_context__bb_width_20` | 0.00742 | 0.0165 |
| 3 | `ma_geometry__body` | 0.00707 | 0.0030 |
| 4 | `ma_geometry__dist_std_20` | 0.00631 | 0.0183 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.00483 | 0.0057 |
| 6 | `ma_geometry__dist_acc` | 0.00388 | 0.0000 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00358 | 0.0180 |
| 8 | `ma_cross_context__adx_14` | 0.00325 | 0.0080 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00300 | 0.0000 |
| 10 | `ma_geometry__dist` | 0.00275 | 0.0372 |
| 11 | `ma_cross_context__di_agree_dir` | 0.00261 | 0.0464 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00259 | 0.0405 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00259 | 0.0401 |
| 14 | `ma_cross_context__parkinson_20` | 0.00178 | 0.0701 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.27 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.77 ⚠️ |
| `ma_cross_context__dist_high_w2` | 2.64 ✅ |
| `ma_geometry__body` | 2.52 ✅ |
| `ma_geometry__dist_acc` | 2.46 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.15 ✅ |
| `ma_cross_context__vol_rank_200` | 1.99 ✅ |
| `ma_cross_context__adx_14` | 1.80 ✅ |
| `ma_geometry__dist_std_20` | 1.55 ✅ |
| `ma_geometry__dist` | 1.39 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.14 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |
| `ma_cross_context__di_agree_dir` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03024, top_mi=0.0701, max_vif=6.27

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
