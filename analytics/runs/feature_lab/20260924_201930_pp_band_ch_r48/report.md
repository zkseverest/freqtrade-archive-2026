# Feature Lab: pp_band_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02515 | 0.1965 |
| 2 | `ma_geometry__slope_short_10` | 0.01516 | 0.0200 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00996 | 0.0191 |
| 4 | `ma_cross_context__natr_14` | 0.00895 | 0.8114 |
| 5 | `ma_cross_context__parkinson_20` | 0.00709 | 0.5876 |
| 6 | `ma_geometry__bar_range` | 0.00502 | 0.0208 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00447 | 0.0076 |
| 8 | `ma_geometry__dist_max_20` | 0.00400 | 0.0071 |
| 9 | `ma_geometry__bar_above_long` | 0.00391 | 0.0309 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00389 | 0.0577 |
| 11 | `ma_geometry__body` | 0.00332 | 0.0079 |
| 12 | `ma_cross_context__cusum_bars_since_f` | 0.00324 | 0.0560 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00284 | 0.0492 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00269 | 0.0335 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 6.05 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.54 ⚠️ |
| `ma_cross_context__dist_low_w1` | 3.10 ✅ |
| `ma_cross_context__vol_rank_200` | 2.53 ✅ |
| `ma_cross_context__dist_low_w2` | 2.03 ✅ |
| `ma_cross_context__vol_x_adx` | 1.99 ✅ |
| `ma_geometry__dist_max_20` | 1.98 ✅ |
| `ma_geometry__bar_above_long` | 1.61 ✅ |
| `ma_geometry__body` | 1.43 ✅ |
| `ma_geometry__slope_short_10` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.28 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.20 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02515, top_mi=0.8114, max_vif=6.05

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
