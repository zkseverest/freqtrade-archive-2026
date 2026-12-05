# Feature Lab: pp_band_fa_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01215 | 0.0314 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.00749 | 0.0142 |
| 3 | `ma_geometry__body` | 0.00602 | 0.0000 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00565 | 0.0187 |
| 5 | `ma_cross_context__parkinson_20` | 0.00560 | 0.0380 |
| 6 | `ma_geometry_ext__px_above_long_frac_50` | 0.00517 | 0.0199 |
| 7 | `ma_geometry__slope_short_10` | 0.00504 | 0.0413 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00315 | 0.0150 |
| 9 | `ma_geometry__dist_max_20` | 0.00305 | 0.0161 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00287 | 0.0179 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00260 | 0.0056 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00178 | 0.0000 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00177 | 0.0070 |
| 14 | `ma_geometry__slope_long_20` | 0.00173 | 0.0098 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.77 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 7.54 ⚠️ |
| `ma_cross_context__pos_in_w2` | 4.76 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 3.58 ✅ |
| `ma_cross_context__bb_width_20` | 3.08 ✅ |
| `ma_cross_context__parkinson_20` | 2.81 ✅ |
| `ma_geometry__body` | 2.67 ✅ |
| `ma_geometry__dist_max_20` | 2.61 ✅ |
| `ma_cross_context__dist_low_m1` | 1.79 ✅ |
| `ma_geometry__slope_short_10` | 1.39 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.26 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.12 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.11 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01215, top_mi=0.0413, max_vif=7.77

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
