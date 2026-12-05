# Feature Lab: tc_emaslope_ob_aave

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_120` | 0.02070 | 0.1602 |
| 2 | `smart_money__ob_bear_dist` | 0.01790 | 0.1115 |
| 3 | `strategy_metrics__tail_ratio_168` | 0.01777 | 0.1183 |
| 4 | `swing_position__dist_to_low_240` | 0.01351 | 0.1082 |
| 5 | `strategy_metrics__kelly_168` | 0.01312 | 0.1418 |
| 6 | `time__dom_sin` | 0.01253 | 0.1814 |
| 7 | `regime__trend_strength_50` | 0.01021 | 0.1287 |
| 8 | `momentum__roc_20` | 0.00967 | 0.1790 |
| 9 | `levels__dist_roll24l` | 0.00963 | 0.1304 |
| 10 | `time__dow_sin` | 0.00659 | 0.1242 |
| 11 | `strategy_metrics__vov_168` | 0.00630 | 0.1190 |
| 12 | `strategy_metrics__kelly_24` | 0.00591 | 0.1472 |
| 13 | `prediction_proxy__ppx_consensus_12` | 0.00584 | 0.1339 |
| 14 | `smart_money__fvg_bear_resist_dist` | 0.00480 | 0.1609 |
| 15 | `prediction_proxy__ppx_consensus_24` | 0.00452 | 0.2278 |
| 16 | `volume__mfi_28` | 0.00430 | 0.1553 |
| 17 | `swing_position__swing_pos_240` | 0.00419 | 0.1470 |
| 18 | `ichimoku__price_to_cloud_bot` | 0.00360 | 0.2499 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_240` | 7.76 ⚠️ |
| `prediction_proxy__ppx_consensus_24` | 7.24 ⚠️ |
| `swing_position__swing_pos_120` | 6.07 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 5.68 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 5.37 ⚠️ |
| `strategy_metrics__kelly_168` | 5.01 ⚠️ |
| `strategy_metrics__kelly_24` | 4.50 ✅ |
| `regime__trend_strength_50` | 4.29 ✅ |
| `volume__mfi_28` | 3.67 ✅ |
| `momentum__roc_20` | 3.62 ✅ |
| `smart_money__fvg_bear_resist_dist` | 3.54 ✅ |
| `levels__dist_roll24l` | 2.91 ✅ |
| `strategy_metrics__tail_ratio_168` | 2.85 ✅ |
| `swing_position__dist_to_low_240` | 2.49 ✅ |
| `strategy_metrics__vov_168` | 1.34 ✅ |
| `smart_money__ob_bear_dist` | 1.26 ✅ |
| `time__dow_sin` | 1.14 ✅ |
| `time__dom_sin` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02070, top_mi=0.2499, max_vif=7.76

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

![joint_smart_money_ob_bear_dist](plots/joint_smart_money_ob_bear_dist.png)

![joint_strategy_metrics_tail_ratio_168](plots/joint_strategy_metrics_tail_ratio_168.png)

![joint_swing_position_swing_pos_120](plots/joint_swing_position_swing_pos_120.png)
