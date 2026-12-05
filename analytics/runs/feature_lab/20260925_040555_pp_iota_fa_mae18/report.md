# Feature Lab: pp_iota_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03387 | 0.0009 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.01142 | 0.0041 |
| 3 | `ma_cross_context__adx_28` | 0.01118 | 0.0029 |
| 4 | `ma_geometry__upper_wick` | 0.00695 | 0.0208 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00637 | 0.0411 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.00559 | 0.0151 |
| 7 | `ma_cross_context__parkinson_20` | 0.00520 | 0.0366 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00442 | 0.0185 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00409 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00332 | 0.0253 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00296 | 0.0029 |
| 12 | `ma_geometry__slope_short_10` | 0.00263 | 0.0068 |
| 13 | `ma_geometry_ext__atr_vs_dist` | 0.00243 | 0.0248 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00229 | 0.0086 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.42 ✅ |
| `ma_cross_context__vol_rank_200` | 2.05 ✅ |
| `ma_cross_context__adx_rank_200` | 1.86 ✅ |
| `ma_cross_context__adx_28` | 1.84 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.44 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.43 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.29 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.10 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.08 ✅ |
| `ma_geometry__slope_short_10` | 1.07 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.06 ✅ |
| `ma_geometry__upper_wick` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03387, top_mi=0.0411, max_vif=2.42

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
