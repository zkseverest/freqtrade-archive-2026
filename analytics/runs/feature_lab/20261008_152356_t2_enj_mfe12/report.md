# Feature Lab: t2_enj_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__pos_in_w2` | 0.02004 | 0.0120 |
| 2 | `ma_cross_context__adx_28` | 0.01181 | 0.0063 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01132 | 0.0000 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.01086 | 0.0000 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.01032 | 0.0000 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00827 | 0.0422 |
| 7 | `ma_geometry__body` | 0.00672 | 0.0554 |
| 8 | `ma_geometry__lower_wick` | 0.00634 | 0.0142 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00583 | 0.0245 |
| 10 | `ma_geometry__slope_long_3` | 0.00575 | 0.0000 |
| 11 | `ma_geometry__body_to_range` | 0.00517 | 0.0000 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00501 | 0.0262 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00470 | 0.0077 |
| 14 | `ma_geometry__dist_max_20` | 0.00393 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 3.31 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.25 ✅ |
| `ma_geometry__slope_long_3` | 2.18 ✅ |
| `ma_geometry__lower_wick` | 2.07 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.99 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.68 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.66 ✅ |
| `ma_cross_context__adx_28` | 1.65 ✅ |
| `ma_geometry__dist_max_20` | 1.63 ✅ |
| `ma_cross_context__pos_in_w2` | 1.59 ✅ |
| `ma_geometry__body_to_range` | 1.48 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.21 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.12 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02004, top_mi=0.0554, max_vif=3.31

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
