# Feature Lab: pp_band_ch_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01842 | 0.2146 |
| 2 | `ma_cross_context__parkinson_20` | 0.01802 | 0.4261 |
| 3 | `ma_geometry__bar_above_long` | 0.01009 | 0.0404 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.01006 | 0.0350 |
| 5 | `ma_geometry_ext__px_above_short_frac_20` | 0.00862 | 0.0197 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00811 | 0.0267 |
| 7 | `ma_cross_context__adx_28` | 0.00730 | 0.0326 |
| 8 | `ma_geometry__slope_short_10` | 0.00688 | 0.0421 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00606 | 0.1262 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00541 | 0.0470 |
| 11 | `ma_cross_context__cusum_net_f` | 0.00477 | 0.0328 |
| 12 | `ma_cross_context__di_plus` | 0.00449 | 0.0186 |
| 13 | `ma_geometry_ext__bars_to_cross_est` | 0.00333 | 0.0118 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00268 | 0.0688 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.81 ✅ |
| `ma_cross_context__parkinson_20` | 3.74 ✅ |
| `ma_geometry__bar_above_long` | 1.87 ✅ |
| `ma_cross_context__vol_rank_200` | 1.70 ✅ |
| `ma_cross_context__di_plus` | 1.69 ✅ |
| `ma_cross_context__cusum_net_f` | 1.35 ✅ |
| `ma_cross_context__dist_low_w2` | 1.31 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.30 ✅ |
| `ma_geometry__slope_short_10` | 1.29 ✅ |
| `ma_cross_context__adx_28` | 1.22 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.02 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01842, top_mi=0.4261, max_vif=3.81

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_bar_above_long](plots/joint_ma_geometry_bar_above_long.png)
