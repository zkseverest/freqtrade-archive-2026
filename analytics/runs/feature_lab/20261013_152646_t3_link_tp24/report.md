# Feature Lab: t3_link_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_align_f_s` | 0.01584 | 0.0149 |
| 2 | `ma_cross_context__cusum_rate_96` | 0.01394 | 0.0089 |
| 3 | `ma_cross_context__adx_change_1` | 0.01200 | 0.0106 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01151 | 0.0017 |
| 5 | `ma_cross_context__di_minus` | 0.01148 | 0.0256 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00704 | 0.0093 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00658 | 0.0107 |
| 8 | `ma_geometry__body` | 0.00626 | 0.0000 |
| 9 | `ma_geometry_ext__curv_short_5` | 0.00577 | 0.0207 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00487 | 0.0038 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00462 | 0.0174 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00394 | 0.0600 |
| 13 | `ma_geometry__approach_gap` | 0.00294 | 0.0000 |
| 14 | `ma_cross_context__adx_28` | 0.00185 | 0.0053 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.27 ✅ |
| `ma_cross_context__dist_high_w2` | 3.92 ✅ |
| `ma_cross_context__di_minus` | 2.84 ✅ |
| `ma_cross_context__adx_28` | 2.40 ✅ |
| `ma_cross_context__adx_fast_slow` | 2.25 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.92 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.71 ✅ |
| `ma_geometry__body` | 1.54 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.47 ✅ |
| `ma_cross_context__adx_change_1` | 1.45 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.25 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01584, top_mi=0.0600, max_vif=4.27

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)
