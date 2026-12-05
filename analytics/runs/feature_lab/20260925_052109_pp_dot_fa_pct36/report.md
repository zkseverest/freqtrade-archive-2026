# Feature Lab: pp_dot_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_fast_slow` | 0.02015 | 0.0666 |
| 2 | `ma_geometry__dist_lag5` | 0.01989 | 0.0166 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.01697 | 0.0425 |
| 4 | `ma_geometry__slope_short_10` | 0.01372 | 0.0147 |
| 5 | `ma_cross_context__dist_low_w2` | 0.01340 | 0.0203 |
| 6 | `ma_cross_context__parkinson_20` | 0.01328 | 1.1678 |
| 7 | `ma_geometry__dist_pct` | 0.01218 | 0.0528 |
| 8 | `ma_cross_context__adx_28` | 0.01207 | 0.0337 |
| 9 | `ma_cross_context__range_w1` | 0.01055 | 0.0155 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00885 | 0.0340 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00845 | 0.0288 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00761 | 0.0550 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00597 | 0.0163 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 3.42 ✅ |
| `ma_geometry__dist_lag5` | 2.68 ✅ |
| `ma_geometry__dist_pct` | 2.63 ✅ |
| `ma_cross_context__dist_high_w2` | 2.62 ✅ |
| `ma_cross_context__dist_low_w2` | 2.11 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.97 ✅ |
| `ma_cross_context__range_w1` | 1.92 ✅ |
| `ma_cross_context__adx_28` | 1.70 ✅ |
| `ma_geometry__slope_short_10` | 1.56 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.49 ✅ |
| `ma_cross_context__parkinson_20` | 1.14 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02015, top_mi=1.1678, max_vif=3.42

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

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
