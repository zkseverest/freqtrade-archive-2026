# Feature Lab: fn_FIL_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_bars_since_s` | 0.02240 | 0.0478 |
| 2 | `ma_geometry__body_to_range` | 0.01235 | 0.0000 |
| 3 | `ma_cross_context__parkinson_20` | 0.01153 | 0.0177 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01019 | 0.0305 |
| 5 | `ma_cross_context__di_ratio` | 0.00955 | 0.0545 |
| 6 | `ma_cross_context__atr_change_10` | 0.00930 | 0.0151 |
| 7 | `ma_geometry__dist_std_20` | 0.00656 | 0.0000 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00578 | 0.0466 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00543 | 0.0305 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00509 | 0.0595 |
| 11 | `ma_cross_context__di_minus` | 0.00509 | 0.0186 |
| 12 | `ma_geometry__prev_state_len` | 0.00373 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00366 | 0.0041 |
| 14 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00350 | 0.0175 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.03 ⚠️ |
| `ma_cross_context__di_minus` | 5.39 ⚠️ |
| `ma_cross_context__cusum_bars_since_s` | 5.05 ⚠️ |
| `ma_cross_context__cusum_fill_pos_s` | 4.28 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.00 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.08 ✅ |
| `ma_cross_context__atr_change_10` | 1.65 ✅ |
| `ma_geometry__dist_std_20` | 1.32 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.25 ✅ |
| `ma_cross_context__parkinson_20` | 1.22 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.17 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_geometry__prev_state_len` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02240, top_mi=0.0595, max_vif=6.03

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
