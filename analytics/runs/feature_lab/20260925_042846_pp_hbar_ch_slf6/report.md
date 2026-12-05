# Feature Lab: pp_hbar_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_m1` | 0.04547 | 0.0087 |
| 2 | `ma_cross_context__cusum_net_s` | 0.02914 | 0.0179 |
| 3 | `ma_geometry__body_to_range` | 0.02869 | 0.0202 |
| 4 | `ma_cross_context__vol_rank_200` | 0.02137 | 0.0241 |
| 5 | `ma_cross_context__adx_slope_5` | 0.01649 | 0.0153 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00730 | 0.0169 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00530 | 0.0196 |
| 8 | `ma_geometry__slope_long_10` | 0.00514 | 0.0022 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00498 | 0.0076 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00450 | 0.0313 |
| 11 | `ma_geometry__lower_wick` | 0.00386 | 0.0181 |
| 12 | `ma_geometry__dist_lag1` | 0.00386 | 0.0041 |
| 13 | `ma_cross_context__atr_change_10` | 0.00343 | 0.0000 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00331 | 0.0219 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 6.63 ⚠️ |
| `ma_cross_context__vol_rank_200` | 4.04 ✅ |
| `ma_geometry__slope_long_10` | 3.26 ✅ |
| `ma_cross_context__vol_x_adx` | 3.06 ✅ |
| `ma_cross_context__dist_low_w2` | 2.93 ✅ |
| `ma_geometry__dist_lag1` | 2.70 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.30 ✅ |
| `ma_cross_context__cusum_net_s` | 1.90 ✅ |
| `ma_cross_context__atr_change_10` | 1.61 ✅ |
| `ma_cross_context__adx_slope_5` | 1.52 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.45 ✅ |
| `ma_cross_context__pos_in_m1` | 1.43 ✅ |
| `ma_geometry__body_to_range` | 1.33 ✅ |
| `ma_geometry__lower_wick` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04547, top_mi=0.0313, max_vif=6.63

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
