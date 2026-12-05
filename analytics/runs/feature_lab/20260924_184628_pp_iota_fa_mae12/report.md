# Feature Lab: pp_iota_fa_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02804 | 0.0185 |
| 2 | `ma_geometry__efficiency_20` | 0.01322 | 0.0040 |
| 3 | `ma_geometry_ext__px_vs_mid` | 0.00631 | 0.0000 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00558 | 0.0029 |
| 5 | `ma_geometry__dist_min_20` | 0.00411 | 0.0197 |
| 6 | `ma_cross_context__di_minus` | 0.00352 | 0.0476 |
| 7 | `ma_cross_context__adx_14` | 0.00317 | 0.0582 |
| 8 | `ma_cross_context__adx_change_1` | 0.00259 | 0.0066 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00235 | 0.0576 |
| 10 | `ma_cross_context__parkinson_20` | 0.00232 | 0.0576 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00223 | 0.0211 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00145 | 0.0066 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00096 | 0.0022 |
| 14 | `ma_geometry__n_cross_100` | 0.00087 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.64 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 3.40 ✅ |
| `ma_cross_context__pos_in_w1` | 2.58 ✅ |
| `ma_geometry__dist_min_20` | 2.45 ✅ |
| `ma_cross_context__adx_change_1` | 2.45 ✅ |
| `ma_cross_context__di_minus` | 2.32 ✅ |
| `ma_cross_context__adx_slope_5` | 2.18 ✅ |
| `ma_cross_context__adx_14` | 1.85 ✅ |
| `ma_cross_context__vol_rank_200` | 1.73 ✅ |
| `ma_cross_context__parkinson_20` | 1.41 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.35 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.27 ✅ |
| `ma_geometry__efficiency_20` | 1.10 ✅ |
| `ma_geometry__n_cross_100` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02804, top_mi=0.0582, max_vif=5.64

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
