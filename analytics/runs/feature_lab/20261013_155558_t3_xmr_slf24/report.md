# Feature Lab: t3_xmr_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_acc` | 0.01161 | 0.0000 |
| 2 | `ma_cross_context__atr_change_10` | 0.01078 | 0.0231 |
| 3 | `ma_cross_context__cusum_rate_96` | 0.00839 | 0.0366 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00839 | 0.0044 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00793 | 0.0110 |
| 6 | `ma_geometry__dist` | 0.00711 | 0.0000 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00584 | 0.0209 |
| 8 | `ma_geometry__dist_lag5` | 0.00414 | 0.0000 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00396 | 0.0162 |
| 10 | `ma_cross_context__squeeze_age` | 0.00389 | 0.0110 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00341 | 0.0020 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00313 | 0.0148 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00269 | 0.0012 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00246 | 0.0002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.27 ✅ |
| `ma_geometry__dist` | 2.90 ✅ |
| `ma_cross_context__dist_low_w1` | 2.65 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.33 ✅ |
| `ma_cross_context__dist_low_w2` | 2.21 ✅ |
| `ma_cross_context__dist_high_w1` | 2.18 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.00 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.97 ✅ |
| `ma_cross_context__atr_change_10` | 1.91 ✅ |
| `ma_geometry__dist_acc` | 1.62 ✅ |
| `ma_cross_context__vol_x_adx` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.27 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01161, top_mi=0.0366, max_vif=3.27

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
