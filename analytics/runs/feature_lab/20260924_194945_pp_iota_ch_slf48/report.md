# Feature Lab: pp_iota_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bars_since_high_w1` | 0.02336 | 0.0148 |
| 2 | `ma_cross_context__vol_rank_200` | 0.02072 | 0.0410 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01699 | 0.0104 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00955 | 0.0598 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00790 | 0.0487 |
| 6 | `ma_cross_context__di_plus` | 0.00712 | 0.0920 |
| 7 | `ma_geometry__body` | 0.00499 | 0.0439 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00422 | 0.0000 |
| 9 | `ma_geometry__dist_lag1` | 0.00355 | 0.0139 |
| 10 | `ma_geometry__slope_long_20` | 0.00343 | 0.0515 |
| 11 | `ma_geometry__slope_long_3` | 0.00255 | 0.0643 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00236 | 0.0114 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00171 | 0.0381 |
| 14 | `ma_geometry__lower_wick` | 0.00161 | 0.0098 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 6.06 ⚠️ |
| `ma_geometry__slope_long_20` | 5.19 ⚠️ |
| `ma_cross_context__di_plus` | 4.41 ✅ |
| `ma_geometry__dist_lag1` | 4.37 ✅ |
| `ma_cross_context__dist_low_w1` | 4.15 ✅ |
| `ma_cross_context__pos_in_w2` | 3.73 ✅ |
| `ma_geometry__body` | 2.03 ✅ |
| `ma_cross_context__vol_rank_200` | 1.44 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.37 ✅ |
| `ma_cross_context__cusum_net_f` | 1.33 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.29 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.28 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02336, top_mi=0.0920, max_vif=6.06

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
