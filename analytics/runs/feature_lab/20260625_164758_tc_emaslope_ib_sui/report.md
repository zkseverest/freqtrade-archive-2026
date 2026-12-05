# Feature Lab: tc_emaslope_ib_sui

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.01820 | 0.1485 |
| 2 | `momentum__rsi_21` | 0.01799 | 0.2717 |
| 3 | `multi_timeframe__1d_atr_pct` | 0.01684 | 0.1730 |
| 4 | `microstructure__cvd_change_50` | 0.01060 | 0.1858 |
| 5 | `strategy_metrics__tail_ratio_72` | 0.00966 | 0.1531 |
| 6 | `smart_money__ob_bull_dist` | 0.00856 | 0.1632 |
| 7 | `levels__dist_pwl` | 0.00797 | 0.1572 |
| 8 | `swing_position__swing_pos_120` | 0.00703 | 0.2467 |
| 9 | `strategy_metrics__calmar_72` | 0.00561 | 0.1955 |
| 10 | `strategy_metrics__kelly_72` | 0.00551 | 0.2475 |
| 11 | `smart_money__bos_low_dist_20` | 0.00536 | 0.1804 |
| 12 | `macd_extended__macd_zscore_50` | 0.00439 | 0.3011 |
| 13 | `levels__dist_roll120h` | 0.00413 | 0.1695 |
| 14 | `swing_position__dist_to_low_240` | 0.00283 | 0.1794 |
| 15 | `smart_money__fvg_bear_count_50` | 0.00276 | 0.1922 |
| 16 | `microstructure__cvd_change_20` | 0.00266 | 0.1547 |
| 17 | `microstructure__cvd_rel_20` | 0.00166 | 0.1957 |
| 18 | `momentum__roc_20` | 0.00144 | 0.1705 |
| 19 | `trend__ema_dist_200` | 0.00141 | 0.1778 |
| 20 | `prediction_proxy__ppx_momentum_96` | 0.00139 | 0.1544 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_rel_20` | 4.84 ✅ |
| `momentum__roc_20` | 3.02 ✅ |
| `momentum__rsi_21` | 2.19 ✅ |
| `strategy_metrics__calmar_72` | 1.88 ✅ |
| `trend__ema_dist_200` | 1.79 ✅ |
| `microstructure__cvd_change_50` | 1.78 ✅ |
| `microstructure__cvd_change_20` | 1.78 ✅ |
| `macd_extended__macd_zscore_50` | 1.76 ✅ |
| `smart_money__bos_low_dist_20` | 1.59 ✅ |
| `swing_position__swing_pos_120` | 1.53 ✅ |
| `strategy_metrics__kelly_72` | 1.48 ✅ |
| `levels__dist_roll120h` | 1.27 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.26 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.26 ✅ |
| `smart_money__fvg_bear_count_50` | 1.21 ✅ |
| `swing_position__dist_to_low_240` | 1.11 ✅ |
| `levels__dist_pwl` | 1.10 ✅ |
| `smart_money__ob_bull_dist` | 1.08 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.05 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01820, top_mi=0.3011, max_vif=4.84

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

![joint_momentum_rsi_21](plots/joint_momentum_rsi_21.png)

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)
