# Feature Lab: t2_avax_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01244 | 0.0311 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01074 | 0.0043 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.00983 | 0.0145 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00771 | 0.0224 |
| 5 | `ma_cross_context__bb_width_20` | 0.00753 | 0.1711 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00700 | 0.0280 |
| 7 | `ma_geometry__bar_range` | 0.00684 | 0.0000 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00629 | 0.0378 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00430 | 0.0008 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00426 | 0.0256 |
| 11 | `ma_cross_context__adx_change_1` | 0.00425 | 0.0193 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00413 | 0.0117 |
| 13 | `ma_cross_context__parkinson_20` | 0.00378 | 0.3058 |
| 14 | `ma_cross_context__atr_change_10` | 0.00371 | 0.0028 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.53 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.28 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.82 ✅ |
| `ma_cross_context__dist_low_w1` | 2.20 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.78 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.65 ✅ |
| `ma_geometry__bar_range` | 1.55 ✅ |
| `ma_cross_context__dist_low_w2` | 1.53 ✅ |
| `ma_cross_context__adx_change_1` | 1.48 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.44 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.35 ✅ |
| `ma_cross_context__atr_change_10` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01244, top_mi=0.3058, max_vif=6.53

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
