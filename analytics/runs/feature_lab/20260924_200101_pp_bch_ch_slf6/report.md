# Feature Lab: pp_bch_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03157 | 0.0019 |
| 2 | `ma_geometry__body` | 0.01100 | 0.0036 |
| 3 | `ma_geometry__efficiency_20` | 0.00865 | 0.0145 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00802 | 0.0000 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00767 | 0.0156 |
| 6 | `ma_cross_context__di_plus` | 0.00665 | 0.0164 |
| 7 | `ma_geometry__bar_range` | 0.00614 | 0.0087 |
| 8 | `ma_geometry__dist_pct` | 0.00597 | 0.0054 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00485 | 0.0114 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00452 | 0.0079 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00425 | 0.0039 |
| 12 | `ma_cross_context__di_ratio` | 0.00390 | 0.0047 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00389 | 0.0117 |
| 14 | `ma_geometry__body_to_range` | 0.00379 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 7.20 ⚠️ |
| `ma_cross_context__di_plus` | 6.18 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.22 ⚠️ |
| `ma_cross_context__cusum_net_s` | 5.08 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 4.57 ✅ |
| `ma_geometry__body` | 2.94 ✅ |
| `ma_geometry__dist_pct` | 1.90 ✅ |
| `ma_cross_context__vol_rank_200` | 1.66 ✅ |
| `ma_cross_context__parkinson_20` | 1.61 ✅ |
| `ma_geometry__bar_range` | 1.46 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |
| `ma_geometry__efficiency_20` | 1.11 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03157, top_mi=0.0164, max_vif=7.20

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
