# Feature Lab: t3_xlm_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01292 | 0.0170 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01109 | 0.0245 |
| 3 | `ma_geometry__efficiency_20` | 0.01058 | 0.0000 |
| 4 | `ma_cross_context__cusum_net_f` | 0.01029 | 0.0104 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00683 | 0.0472 |
| 6 | `ma_cross_context__squeeze_age` | 0.00638 | 0.0042 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00546 | 0.0607 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00504 | 0.0059 |
| 9 | `ma_geometry__n_cross_100` | 0.00463 | 0.0408 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00329 | 0.0112 |
| 11 | `ma_geometry__upper_wick` | 0.00313 | 0.0000 |
| 12 | `ma_cross_context__parkinson_20` | 0.00153 | 0.0002 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00135 | 0.0551 |
| 14 | `ma_geometry__dist` | 0.00115 | 0.0211 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.16 ✅ |
| `ma_cross_context__vol_x_adx` | 2.43 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.30 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.17 ✅ |
| `ma_cross_context__squeeze_age` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.28 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.28 ✅ |
| `ma_geometry__efficiency_20` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__dist` | 1.13 ✅ |
| `ma_cross_context__cusum_net_f` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.11 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01292, top_mi=0.0607, max_vif=3.16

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
