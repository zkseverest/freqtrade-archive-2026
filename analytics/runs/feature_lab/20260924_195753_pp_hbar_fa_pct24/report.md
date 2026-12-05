# Feature Lab: pp_hbar_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_neg_f` | 0.02158 | 0.0020 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01436 | 0.1880 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01162 | 0.1164 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00750 | 0.0144 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00617 | 0.0105 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00614 | 0.0243 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00443 | 0.0436 |
| 8 | `ma_cross_context__parkinson_20` | 0.00353 | 0.9779 |
| 9 | `ma_cross_context__di_ratio` | 0.00314 | 0.0302 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00238 | 0.0134 |
| 11 | `ma_geometry__slope_short_streak` | 0.00218 | 0.0150 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00193 | 0.0096 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00163 | 0.0223 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00120 | 0.0555 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.47 ✅ |
| `ma_cross_context__vol_rank_200` | 3.28 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.86 ✅ |
| `ma_cross_context__di_ratio` | 1.80 ✅ |
| `ma_cross_context__adx_rank_200` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.50 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.47 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.38 ✅ |
| `ma_cross_context__cusum_net_s` | 1.37 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.18 ✅ |
| `ma_geometry__slope_short_streak` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02158, top_mi=0.9779, max_vif=3.47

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
