# Feature Lab: pp_near_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.02492 | 0.0240 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01656 | 0.0216 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01133 | 0.0139 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.00948 | 0.0070 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00871 | 0.0035 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00824 | 0.0000 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00581 | 0.0114 |
| 8 | `ma_geometry_ext__mid_vs_long` | 0.00385 | 0.0129 |
| 9 | `ma_geometry__lower_wick` | 0.00384 | 0.0013 |
| 10 | `ma_geometry__n_cross_100` | 0.00376 | 0.1407 |
| 11 | `ma_geometry__prev_state_len` | 0.00286 | 0.0066 |
| 12 | `ma_cross_context__adx_14` | 0.00224 | 0.0144 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00202 | 0.0104 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 2.84 ✅ |
| `ma_cross_context__vol_x_adx` | 2.36 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.28 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.17 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.84 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.79 ✅ |
| `ma_cross_context__dist_low_w2` | 1.60 ✅ |
| `ma_geometry__n_cross_100` | 1.55 ✅ |
| `ma_geometry__prev_state_len` | 1.49 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.48 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.34 ✅ |
| `ma_geometry__lower_wick` | 1.08 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02492, top_mi=0.1407, max_vif=2.84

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
