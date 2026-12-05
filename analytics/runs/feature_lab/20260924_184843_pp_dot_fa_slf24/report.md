# Feature Lab: pp_dot_fa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.01038 | 0.0014 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00857 | 0.0240 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00807 | 0.0061 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00730 | 0.0171 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00505 | 0.0287 |
| 6 | `ma_geometry__dist_std_20` | 0.00494 | 0.0000 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00455 | 0.0009 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00360 | 0.0090 |
| 9 | `ma_geometry__body_to_range` | 0.00356 | 0.0000 |
| 10 | `ma_geometry__approach_gap` | 0.00346 | 0.0000 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00326 | 0.0180 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00286 | 0.0048 |
| 13 | `ma_geometry__dist_pct` | 0.00281 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 2.49 ✅ |
| `ma_cross_context__dist_high_m1` | 2.32 ✅ |
| `ma_geometry__approach_gap` | 2.18 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.97 ✅ |
| `ma_cross_context__adx_14` | 1.59 ✅ |
| `ma_cross_context__vol_rank_200` | 1.48 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.46 ✅ |
| `ma_geometry__dist_pct` | 1.42 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.41 ✅ |
| `ma_geometry__body_to_range` | 1.22 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.13 ✅ |
| `ma_geometry__dist_std_20` | 1.06 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01038, top_mi=0.0287, max_vif=2.49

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
