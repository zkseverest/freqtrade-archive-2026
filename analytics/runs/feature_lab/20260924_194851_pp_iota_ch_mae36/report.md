# Feature Lab: pp_iota_ch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.04266 | 0.0659 |
| 2 | `ma_geometry__approach_gap` | 0.00660 | 0.0149 |
| 3 | `ma_cross_context__pos_in_w2` | 0.00606 | 0.0188 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.00588 | 0.0568 |
| 5 | `ma_geometry__bar_range` | 0.00379 | 0.0000 |
| 6 | `ma_geometry__dist_z_50` | 0.00362 | 0.0019 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00298 | 0.0682 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00237 | 0.0000 |
| 9 | `ma_geometry_ext__px_vs_mid` | 0.00114 | 0.0104 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00105 | 0.0000 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00101 | 0.0108 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00099 | 0.0141 |
| 13 | `ma_geometry__dist_min_20` | 0.00072 | 0.0000 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00070 | 0.0633 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.22 ⚠️ |
| `ma_geometry__dist_z_50` | 3.41 ✅ |
| `ma_cross_context__pos_in_w2` | 3.40 ✅ |
| `ma_geometry__dist_min_20` | 3.08 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.88 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.43 ✅ |
| `ma_geometry__approach_gap` | 1.29 ✅ |
| `ma_geometry__bar_range` | 1.28 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.28 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.23 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.19 ✅ |
| `ma_cross_context__vol_rank_200` | 1.18 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04266, top_mi=0.0682, max_vif=7.22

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
