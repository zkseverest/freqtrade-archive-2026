# Feature Lab: pp_iota_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.08304 | 0.0340 |
| 2 | `ma_cross_context__cusum_net_f` | 0.02081 | 0.0755 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01153 | 0.0000 |
| 4 | `ma_geometry__upper_wick` | 0.01066 | 0.0130 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00841 | 0.0239 |
| 6 | `ma_cross_context__di_plus` | 0.00639 | 0.0259 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00570 | 0.0217 |
| 8 | `ma_geometry__slope_long_3` | 0.00527 | 0.0425 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00507 | 0.0137 |
| 10 | `ma_geometry__dist_max_20` | 0.00490 | 0.0045 |
| 11 | `ma_geometry__slope_short_streak` | 0.00472 | 0.0019 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00453 | 0.0212 |
| 13 | `ma_geometry__body_to_range` | 0.00340 | 0.0172 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00295 | 0.0148 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 5.19 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 4.50 ✅ |
| `ma_cross_context__di_plus` | 3.38 ✅ |
| `ma_geometry__slope_short_streak` | 3.23 ✅ |
| `ma_geometry__dist_max_20` | 2.56 ✅ |
| `ma_geometry__upper_wick` | 1.81 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.74 ✅ |
| `ma_cross_context__cusum_net_f` | 1.45 ✅ |
| `ma_geometry__body_to_range` | 1.35 ✅ |
| `ma_cross_context__vol_rank_200` | 1.29 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.25 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.23 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.11 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.08304, top_mi=0.0755, max_vif=5.19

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
