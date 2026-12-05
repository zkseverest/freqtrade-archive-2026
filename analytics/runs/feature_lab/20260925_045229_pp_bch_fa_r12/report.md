# Feature Lab: pp_bch_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.00970 | 0.0298 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00869 | 0.0239 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.00640 | 0.0118 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00628 | 0.0794 |
| 5 | `ma_geometry__dist_min_20` | 0.00410 | 0.0435 |
| 6 | `ma_geometry_ext__px_above_long_frac_50` | 0.00385 | 0.0065 |
| 7 | `ma_cross_context__squeeze_age` | 0.00302 | 0.0505 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00301 | 0.0474 |
| 9 | `ma_geometry__slope_long_10` | 0.00295 | 0.0177 |
| 10 | `ma_geometry_ext__dist_reg_slope_10` | 0.00255 | 0.0320 |
| 11 | `ma_cross_context__adx_28` | 0.00237 | 0.0431 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00216 | 0.0149 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00179 | 0.0112 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00163 | 0.0320 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 5.24 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.33 ✅ |
| `ma_geometry__dist_min_20` | 2.39 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.00 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.85 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.79 ✅ |
| `ma_cross_context__adx_rank_200` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.67 ✅ |
| `ma_cross_context__adx_28` | 1.66 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.44 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.31 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.06 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00970, top_mi=0.0794, max_vif=5.24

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
