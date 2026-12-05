# Feature Lab: t3_atom_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01943 | 0.0102 |
| 2 | `ma_cross_context__bb_width_20` | 0.00993 | 0.0057 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00754 | 0.0294 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00524 | 0.0322 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00444 | 0.0114 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00424 | 0.0178 |
| 7 | `ma_geometry__slope_short_streak` | 0.00363 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00352 | 0.0190 |
| 9 | `ma_cross_context__adx_14` | 0.00340 | 0.0173 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00299 | 0.0002 |
| 11 | `ma_geometry__dist` | 0.00275 | 0.0301 |
| 12 | `ma_cross_context__expansion_age` | 0.00191 | 0.0384 |
| 13 | `ma_geometry__bar_above_long` | 0.00177 | 0.0233 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00137 | 0.0046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.37 ⚠️ |
| `ma_geometry__bar_above_long` | 4.76 ✅ |
| `ma_geometry__dist` | 3.36 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.69 ✅ |
| `ma_geometry__slope_short_streak` | 2.44 ✅ |
| `ma_cross_context__bb_width_20` | 2.10 ✅ |
| `ma_cross_context__dist_high_w1` | 1.88 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.77 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.65 ✅ |
| `ma_cross_context__adx_14` | 1.42 ✅ |
| `ma_cross_context__expansion_age` | 1.41 ✅ |
| `ma_cross_context__adx_slope_5` | 1.35 ✅ |
| `ma_cross_context__dist_low_w2` | 1.28 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01943, top_mi=0.0384, max_vif=7.37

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)
