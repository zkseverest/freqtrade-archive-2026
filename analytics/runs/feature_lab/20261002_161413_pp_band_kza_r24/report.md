# Feature Lab: pp_band_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.01429 | 0.0004 |
| 2 | `ma_cross_context__bb_width_20` | 0.00991 | 0.1242 |
| 3 | `ma_cross_context__bars_since_low_w1` | 0.00675 | 0.0097 |
| 4 | `ma_cross_context__pos_in_w1` | 0.00648 | 0.0221 |
| 5 | `ma_cross_context__di_agree_dir` | 0.00465 | 0.0203 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00441 | 0.0472 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00422 | 0.0517 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00404 | 0.0017 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00254 | 0.0054 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00252 | 0.0224 |
| 11 | `ma_geometry__prev_state_len` | 0.00187 | 0.0276 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00083 | 0.0337 |
| 13 | `ma_cross_context__di_ratio` | 0.00080 | 0.0318 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00079 | 0.0526 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 7.44 ⚠️ |
| `ma_cross_context__dist_low_w1` | 4.30 ✅ |
| `ma_cross_context__dist_high_w1` | 3.96 ✅ |
| `ma_cross_context__dist_low_w2` | 2.29 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.60 ✅ |
| `ma_cross_context__adx_slope_5` | 1.42 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.42 ✅ |
| `ma_cross_context__di_ratio` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.23 ✅ |
| `ma_cross_context__bb_width_20` | 1.23 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.19 ✅ |
| `ma_geometry__prev_state_len` | 1.08 ✅ |
| `ma_cross_context__di_agree_dir` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01429, top_mi=0.1242, max_vif=7.44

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)
