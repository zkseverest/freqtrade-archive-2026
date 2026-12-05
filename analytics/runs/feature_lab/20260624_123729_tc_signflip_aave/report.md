# Feature Lab: tc_signflip_aave

**Target:** `sign_flip_rate` {'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_round_c` | 0.03541 | 0.1366 |
| 2 | `strategy_metrics__kelly_168` | 0.02936 | 0.1459 |
| 3 | `swing_position__dist_to_low_240` | 0.01307 | 0.0881 |
| 4 | `strategy_metrics__ret_skew_168` | 0.00982 | 0.1089 |
| 5 | `strategy_metrics__ret_kurt_72` | 0.00616 | 0.1453 |
| 6 | `impulse__accel_5` | 0.00580 | 0.1097 |
| 7 | `trend__adx_14` | 0.00557 | 0.1119 |
| 8 | `swing_position__dist_to_high_120` | 0.00348 | 0.1428 |
| 9 | `strategy_metrics__win_rate_72` | 0.00325 | 0.0783 |
| 10 | `smart_money__eqh_count_20` | 0.00219 | 0.0946 |
| 11 | `multi_timeframe__1d_trend` | 0.00190 | 0.1280 |
| 12 | `smart_money__fvg_bull_count_50` | 0.00177 | 0.0826 |
| 13 | `trend__dmn_14` | 0.00123 | 0.1329 |
| 14 | `smart_money__fvg_bear_count_30` | 0.00096 | 0.0814 |
| 15 | `levels__inzone_round_c` | 0.00067 | 0.1310 |
| 16 | `volatility__gk_vol_10` | 0.00064 | 0.0908 |
| 17 | `volatility__realized_vol_60` | 0.00059 | 0.2082 |
| 18 | `smart_money__eqh_count_50` | 0.00017 | 0.0808 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__kelly_168` | 2.54 ✅ |
| `swing_position__dist_to_high_120` | 1.95 ✅ |
| `smart_money__fvg_bull_count_50` | 1.69 ✅ |
| `strategy_metrics__ret_skew_168` | 1.67 ✅ |
| `trend__dmn_14` | 1.65 ✅ |
| `strategy_metrics__win_rate_72` | 1.64 ✅ |
| `volatility__gk_vol_10` | 1.46 ✅ |
| `volatility__realized_vol_60` | 1.45 ✅ |
| `smart_money__fvg_bear_count_30` | 1.32 ✅ |
| `smart_money__eqh_count_50` | 1.31 ✅ |
| `multi_timeframe__1d_trend` | 1.30 ✅ |
| `swing_position__dist_to_low_240` | 1.29 ✅ |
| `smart_money__eqh_count_20` | 1.21 ✅ |
| `strategy_metrics__ret_kurt_72` | 1.20 ✅ |
| `impulse__accel_5` | 1.20 ✅ |
| `trend__adx_14` | 1.14 ✅ |
| `levels__dist_round_c` | 1.10 ✅ |
| `levels__inzone_round_c` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.03541, top_mi=0.2082, max_vif=2.54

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

![joint_levels_dist_round_c](plots/joint_levels_dist_round_c.png)

![joint_strategy_metrics_kelly_168](plots/joint_strategy_metrics_kelly_168.png)

![joint_swing_position_dist_to_low_240](plots/joint_swing_position_dist_to_low_240.png)
