# Feature Lab: pp_band_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__n_cross_100` | 0.01228 | 0.0056 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.01211 | 0.0484 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00777 | 0.0071 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00601 | 0.0275 |
| 5 | `ma_geometry__dist_max_20` | 0.00581 | 0.0386 |
| 6 | `ma_geometry__prev_state_len` | 0.00562 | 0.0000 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00509 | 0.0320 |
| 8 | `ma_cross_context__adx_14` | 0.00495 | 0.0339 |
| 9 | `ma_geometry_ext__dist_reg_slope_10` | 0.00398 | 0.0304 |
| 10 | `ma_geometry__body` | 0.00389 | 0.0000 |
| 11 | `ma_geometry__efficiency_20` | 0.00329 | 0.0096 |
| 12 | `ma_cross_context__cusum_bars_since_f` | 0.00318 | 0.0325 |
| 13 | `ma_geometry__bar_range` | 0.00302 | 0.0000 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00269 | 0.0086 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_reg_slope_10` | 2.56 ✅ |
| `ma_cross_context__adx_14` | 2.41 ✅ |
| `ma_cross_context__vol_x_adx` | 2.37 ✅ |
| `ma_geometry__dist_max_20` | 2.05 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.41 ✅ |
| `ma_geometry__bar_range` | 1.35 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.34 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.30 ✅ |
| `ma_geometry__prev_state_len` | 1.30 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.29 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__n_cross_100` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |
| `ma_geometry__body` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01228, top_mi=0.0484, max_vif=2.56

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_n_cross_100](plots/joint_ma_geometry_n_cross_100.png)
