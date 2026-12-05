# Feature Lab: pp_hbar_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.04286 | 0.0358 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.02319 | 0.0775 |
| 3 | `ma_geometry__body` | 0.02163 | 0.0000 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01431 | 0.0080 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.01120 | 0.0000 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.00841 | 0.0159 |
| 7 | `ma_geometry__approach_gap` | 0.00821 | 0.0000 |
| 8 | `ma_geometry__upper_wick` | 0.00380 | 0.0215 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00308 | 0.0181 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00275 | 0.0439 |
| 11 | `ma_geometry__slope_long_20` | 0.00233 | 0.0096 |
| 12 | `ma_geometry__slope_long_10` | 0.00232 | 0.0000 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00231 | 0.0967 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00229 | 0.0315 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__close_pos_in_bar` | 3.38 ✅ |
| `ma_geometry__body` | 3.28 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.94 ✅ |
| `ma_cross_context__cusum_net_s` | 1.90 ✅ |
| `ma_geometry__slope_long_10` | 1.89 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.87 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.86 ✅ |
| `ma_geometry__upper_wick` | 1.86 ✅ |
| `ma_geometry__slope_long_20` | 1.53 ✅ |
| `ma_cross_context__dist_low_m1` | 1.45 ✅ |
| `ma_cross_context__adx_rank_200` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.32 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04286, top_mi=0.0967, max_vif=3.38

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
