# Feature Lab: t4_sui_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__short_vs_mid` | 0.01555 | 0.0769 |
| 2 | `ma_cross_context__adx_rank_200` | 0.01522 | 0.0865 |
| 3 | `ma_cross_context__dist_high_w2` | 0.01234 | 0.1069 |
| 4 | `ma_cross_context__dist_high_w1` | 0.00743 | 0.0222 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00612 | 0.0104 |
| 6 | `ma_cross_context__pos_in_w1` | 0.00392 | 0.0429 |
| 7 | `ma_geometry__prev_state_len` | 0.00337 | 0.0046 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00265 | 0.0566 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00255 | 0.0594 |
| 10 | `ma_geometry__n_cross_100` | 0.00199 | 0.0349 |
| 11 | `ma_cross_context__adx_change_1` | 0.00186 | 0.0348 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00126 | 0.0219 |
| 13 | `ma_geometry__slope_short_streak` | 0.00085 | 0.0437 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00063 | 0.0116 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 4.87 ✅ |
| `ma_cross_context__dist_high_w1` | 3.51 ✅ |
| `ma_cross_context__pos_in_w1` | 3.44 ✅ |
| `ma_geometry__slope_short_streak` | 3.08 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.53 ✅ |
| `ma_geometry__prev_state_len` | 1.52 ✅ |
| `ma_cross_context__dist_high_w2` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.52 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.46 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.44 ✅ |
| `ma_geometry__n_cross_100` | 1.33 ✅ |
| `ma_cross_context__adx_change_1` | 1.28 ✅ |
| `ma_cross_context__adx_rank_200` | 1.23 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01555, top_mi=0.1069, max_vif=4.87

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_short_vs_mid](plots/joint_ma_geometry_ext_short_vs_mid.png)
