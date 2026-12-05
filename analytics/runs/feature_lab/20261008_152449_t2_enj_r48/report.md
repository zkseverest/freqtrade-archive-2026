# Feature Lab: t2_enj_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__slope_long_20` | 0.02361 | 0.0460 |
| 2 | `ma_cross_context__adx_14` | 0.02015 | 0.0140 |
| 3 | `ma_geometry_ext__ma_long_env_pos` | 0.01556 | 0.0423 |
| 4 | `ma_cross_context__cusum_fill_pos_f` | 0.01296 | 0.0184 |
| 5 | `ma_geometry__efficiency_20` | 0.01165 | 0.0148 |
| 6 | `ma_geometry__dist_acc` | 0.00939 | 0.0000 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00931 | 0.0442 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00695 | 0.0264 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00653 | 0.0546 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00528 | 0.0261 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00460 | 0.0188 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00457 | 0.0537 |
| 13 | `ma_geometry__dist` | 0.00453 | 0.0090 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00407 | 0.0152 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 3.99 ✅ |
| `ma_geometry__dist` | 2.80 ✅ |
| `ma_cross_context__pos_in_w2` | 2.60 ✅ |
| `ma_cross_context__vol_x_adx` | 2.34 ✅ |
| `ma_geometry__slope_long_20` | 2.20 ✅ |
| `ma_cross_context__adx_14` | 2.16 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.62 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.53 ✅ |
| `ma_geometry__efficiency_20` | 1.40 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.39 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.33 ✅ |
| `ma_geometry__dist_acc` | 1.33 ✅ |
| `ma_cross_context__adx_slope_5` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02361, top_mi=0.0546, max_vif=3.99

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
