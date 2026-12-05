# Feature Lab: t2_dash_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__efficiency_20` | 0.02058 | 0.0509 |
| 2 | `ma_cross_context__parkinson_20` | 0.02052 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01848 | 0.0236 |
| 4 | `ma_cross_context__atr_change_10` | 0.01642 | 0.0642 |
| 5 | `ma_cross_context__pos_in_m1` | 0.01557 | 0.0135 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.01232 | 0.0368 |
| 7 | `ma_geometry__lower_wick` | 0.01089 | 0.0000 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00802 | 0.0038 |
| 9 | `ma_geometry__dist_min_20` | 0.00775 | 0.0000 |
| 10 | `ma_geometry__bar_range` | 0.00642 | 0.0020 |
| 11 | `ma_geometry__upper_wick` | 0.00636 | 0.0310 |
| 12 | `ma_geometry__body` | 0.00585 | 0.0000 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00420 | 0.0134 |
| 14 | `ma_geometry__dist_std_20` | 0.00380 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.42 ✅ |
| `ma_cross_context__pos_in_m1` | 3.81 ✅ |
| `ma_cross_context__vol_rank_200` | 3.21 ✅ |
| `ma_geometry__body` | 3.11 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.08 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.90 ✅ |
| `ma_geometry__dist_std_20` | 2.19 ✅ |
| `ma_geometry__dist_min_20` | 1.78 ✅ |
| `ma_cross_context__atr_change_10` | 1.51 ✅ |
| `ma_geometry__bar_range` | 1.49 ✅ |
| `ma_cross_context__parkinson_20` | 1.33 ✅ |
| `ma_geometry__lower_wick` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02058, top_mi=0.0642, max_vif=4.42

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
