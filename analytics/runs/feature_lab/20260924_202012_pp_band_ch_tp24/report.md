# Feature Lab: pp_band_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.02402 | 0.0037 |
| 2 | `ma_geometry_ext__ma_long_env_pos` | 0.01230 | 0.0092 |
| 3 | `ma_geometry__slope_short_10` | 0.01196 | 0.0079 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00968 | 0.0110 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00860 | 0.0262 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00841 | 0.0162 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00793 | 0.0249 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00631 | 0.0251 |
| 9 | `ma_cross_context__parkinson_20` | 0.00618 | 0.0180 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00609 | 0.0073 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00600 | 0.0052 |
| 12 | `ma_geometry__dist_max_20` | 0.00485 | 0.0190 |
| 13 | `ma_geometry__body` | 0.00480 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 5.05 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 3.70 ✅ |
| `ma_cross_context__bb_width_20` | 3.08 ✅ |
| `ma_cross_context__parkinson_20` | 2.78 ✅ |
| `ma_geometry__dist_max_20` | 2.58 ✅ |
| `ma_geometry__body` | 2.35 ✅ |
| `ma_cross_context__pos_in_w2` | 2.02 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.33 ✅ |
| `ma_geometry__slope_short_10` | 1.33 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.28 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.28 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.24 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02402, top_mi=0.0262, max_vif=5.05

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
