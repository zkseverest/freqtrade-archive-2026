# Feature Lab: t3_trx_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01421 | 0.0117 |
| 2 | `ma_cross_context__bb_width_20` | 0.01179 | 0.0012 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01081 | 0.0167 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00731 | 0.0283 |
| 5 | `ma_geometry__dist_acc` | 0.00696 | 0.0213 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00546 | 0.0130 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00444 | 0.0139 |
| 8 | `ma_geometry__n_cross_100` | 0.00416 | 0.0000 |
| 9 | `ma_geometry__dist` | 0.00259 | 0.0171 |
| 10 | `ma_geometry_ext__curv_long_10` | 0.00234 | 0.0114 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00190 | 0.0012 |
| 12 | `ma_geometry__bar_range` | 0.00178 | 0.0000 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00175 | 0.0140 |
| 14 | `ma_cross_context__rvol_ratio_10_50` | 0.00161 | 0.0001 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 3.03 ✅ |
| `ma_geometry__dist` | 2.50 ✅ |
| `ma_cross_context__dist_high_w2` | 2.12 ✅ |
| `ma_cross_context__dist_high_m1` | 1.92 ✅ |
| `ma_cross_context__vol_rank_200` | 1.70 ✅ |
| `ma_cross_context__cusum_net_s` | 1.67 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.57 ✅ |
| `ma_geometry__dist_acc` | 1.44 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.43 ✅ |
| `ma_geometry__bar_range` | 1.34 ✅ |
| `ma_cross_context__bb_width_20` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_geometry__n_cross_100` | 1.04 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01421, top_mi=0.0283, max_vif=3.03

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

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
