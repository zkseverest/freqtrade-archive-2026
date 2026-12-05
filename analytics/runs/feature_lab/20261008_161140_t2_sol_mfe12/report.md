# Feature Lab: t2_sol_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02419 | 0.0000 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01973 | 0.0155 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01128 | 0.0132 |
| 4 | `ma_cross_context__range_w1` | 0.01089 | 0.0254 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00945 | 0.0000 |
| 6 | `ma_geometry__dist_pct_rank_200` | 0.00939 | 0.0193 |
| 7 | `ma_geometry__slope_long_10` | 0.00896 | 0.0000 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00759 | 0.0000 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00701 | 0.0082 |
| 10 | `ma_geometry__bar_range` | 0.00658 | 0.0076 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00658 | 0.0553 |
| 12 | `ma_geometry__body_to_range` | 0.00632 | 0.0149 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00629 | 0.0302 |
| 14 | `ma_geometry_ext__slope_short_std_20` | 0.00613 | 0.0447 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.71 ✅ |
| `ma_cross_context__vol_rank_200` | 3.25 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.23 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.57 ✅ |
| `ma_cross_context__range_w1` | 1.51 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.36 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.30 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.29 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_cross_context__adx_slope_5` | 1.19 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.19 ✅ |
| `ma_geometry__body_to_range` | 1.17 ✅ |
| `ma_geometry__slope_long_10` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02419, top_mi=0.0553, max_vif=3.71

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
