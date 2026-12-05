# Feature Lab: t3_xmr_mae12_w24

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.02519 | 0.0770 |
| 2 | `ma_cross_context__atr_change_10` | 0.02272 | 0.0055 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01989 | 0.0514 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01417 | 0.0296 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.01385 | 0.0005 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00854 | 0.0244 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00773 | 0.0200 |
| 8 | `ma_geometry__slope_long_20` | 0.00670 | 0.0035 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00654 | 0.0091 |
| 10 | `ma_geometry__upper_wick` | 0.00559 | 0.0000 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00519 | 0.0465 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00508 | 0.0018 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00501 | 0.0000 |
| 14 | `ma_geometry__bar_range` | 0.00455 | 0.0074 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.81 ✅ |
| `ma_cross_context__vol_rank_200` | 2.18 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.92 ✅ |
| `ma_cross_context__bb_width_20` | 1.77 ✅ |
| `ma_cross_context__dist_low_w2` | 1.68 ✅ |
| `ma_cross_context__pos_in_m1` | 1.50 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.49 ✅ |
| `ma_geometry__slope_long_20` | 1.47 ✅ |
| `ma_cross_context__atr_change_10` | 1.43 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.15 ✅ |
| `ma_geometry__bar_range` | 1.13 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |
| `ma_geometry__upper_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02519, top_mi=0.0770, max_vif=2.81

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
