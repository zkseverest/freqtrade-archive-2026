# Feature Lab: fn_ARPA_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.0, 'mode': 'margin', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02593 | 0.0175 |
| 2 | `ma_geometry__prev_state_len` | 0.00883 | 0.0408 |
| 3 | `ma_cross_context__dist_low_w1` | 0.00611 | 0.0028 |
| 4 | `ma_geometry__bar_above_long` | 0.00602 | 0.0082 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00570 | 0.0416 |
| 6 | `ma_geometry__dist_lag5` | 0.00561 | 0.0000 |
| 7 | `ma_geometry__slope_short_streak` | 0.00328 | 0.0150 |
| 8 | `ma_geometry__upper_wick` | 0.00299 | 0.0576 |
| 9 | `ma_cross_context__bb_width_rank_200` | 0.00281 | 0.0098 |
| 10 | `ma_geometry_ext__px_above_long_frac_50` | 0.00276 | 0.0271 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00271 | 0.0087 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00270 | 0.0108 |
| 13 | `ma_cross_context__di_agree_dir` | 0.00267 | 0.0048 |
| 14 | `ma_cross_context__atr_change_10` | 0.00235 | 0.0268 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 4.44 ✅ |
| `ma_geometry__dist_lag5` | 3.85 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.98 ✅ |
| `ma_geometry__bar_above_long` | 2.83 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.66 ✅ |
| `ma_cross_context__vol_rank_200` | 2.50 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.22 ✅ |
| `ma_geometry__slope_short_streak` | 2.08 ✅ |
| `ma_cross_context__atr_change_10` | 1.39 ✅ |
| `ma_cross_context__dist_low_w1` | 1.38 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.29 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |
| `ma_geometry__prev_state_len` | 1.10 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02593, top_mi=0.0576, max_vif=4.44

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
