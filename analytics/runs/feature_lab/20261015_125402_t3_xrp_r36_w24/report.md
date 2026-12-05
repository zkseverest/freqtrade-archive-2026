# Feature Lab: t3_xrp_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__bars_since_px_cross_short` | 0.01432 | 0.0067 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.01094 | 0.0062 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00853 | 0.0354 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00737 | 0.0561 |
| 5 | `ma_geometry__efficiency_20` | 0.00676 | 0.0141 |
| 6 | `ma_geometry__dist_std_20` | 0.00672 | 0.0000 |
| 7 | `ma_geometry__approach_gap` | 0.00647 | 0.0139 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00370 | 0.0558 |
| 9 | `ma_geometry__body` | 0.00318 | 0.0016 |
| 10 | `ma_geometry__n_cross_50` | 0.00306 | 0.0155 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00293 | 0.0257 |
| 12 | `ma_geometry__n_cross_100` | 0.00180 | 0.0000 |
| 13 | `ma_cross_context__squeeze_age` | 0.00175 | 0.0340 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00168 | 0.0780 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__n_cross_50` | 1.80 ✅ |
| `ma_geometry__n_cross_100` | 1.76 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.74 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.60 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.59 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.56 ✅ |
| `ma_geometry__dist_std_20` | 1.55 ✅ |
| `ma_cross_context__dist_low_w2` | 1.47 ✅ |
| `ma_cross_context__squeeze_age` | 1.36 ✅ |
| `ma_geometry__efficiency_20` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.21 ✅ |
| `ma_geometry__body` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01432, top_mi=0.0780, max_vif=1.80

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
