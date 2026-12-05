# Feature Lab: pp_hbar_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01234 | 0.0291 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00965 | 0.0238 |
| 3 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00546 | 0.0165 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00462 | 0.0023 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00447 | 0.0024 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00407 | 0.0113 |
| 7 | `ma_cross_context__parkinson_20` | 0.00361 | 0.0003 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00237 | 0.0035 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00150 | 0.0000 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00139 | 0.0208 |
| 11 | `ma_cross_context__bb_width_20` | 0.00123 | 0.0016 |
| 12 | `ma_cross_context__bb_pos_20` | 0.00122 | 0.0081 |
| 13 | `ma_cross_context__dist_high_m1` | 0.00120 | 0.0090 |
| 14 | `ma_geometry__bar_range` | 0.00110 | 0.0024 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.29 ✅ |
| `ma_cross_context__parkinson_20` | 3.97 ✅ |
| `ma_cross_context__pos_in_w2` | 2.30 ✅ |
| `ma_cross_context__vol_rank_200` | 1.93 ✅ |
| `ma_cross_context__bb_pos_20` | 1.82 ✅ |
| `ma_cross_context__dist_high_m1` | 1.71 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.65 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.55 ✅ |
| `ma_geometry__bar_range` | 1.44 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.36 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.26 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.18 ✅ |
| `ma_cross_context__adx_slope_5` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01234, top_mi=0.0291, max_vif=4.29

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
