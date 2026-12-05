# Feature Lab: tc_regimepers_xmr

**Target:** `regime_persistence` {'ema_fast': 50, 'ema_slow': 200, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__cur_dd_168` | 0.08383 | 0.0845 |
| 2 | `levels__dist_pwh` | 0.07622 | 0.1248 |
| 3 | `smart_money__fvg_bull_count_50` | 0.04127 | 0.0627 |
| 4 | `strategy_metrics__kelly_168` | 0.02523 | 0.1141 |
| 5 | `regime__trend_strength_100` | 0.02417 | 0.1191 |
| 6 | `strategy_metrics__ret_skew_168` | 0.02403 | 0.0959 |
| 7 | `regime__trend_strength_50` | 0.02271 | 0.0754 |
| 8 | `strategy_metrics__max_dd_72` | 0.02033 | 0.1247 |
| 9 | `strategy_metrics__calmar_168` | 0.01717 | 0.1025 |
| 10 | `swing_position__swing_pos_240` | 0.01700 | 0.1026 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.01315 | 0.1168 |
| 12 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01268 | 0.0709 |
| 13 | `prediction_proxy__ppx_consensus_96` | 0.01094 | 0.0672 |
| 14 | `momentum__cci_21` | 0.00931 | 0.0574 |
| 15 | `multi_timeframe__4h_ema_cross` | 0.00901 | 0.0583 |
| 16 | `regime__hurst_50` | 0.00751 | 0.0550 |
| 17 | `time__dom_cos` | 0.00655 | 0.0746 |
| 18 | `swing_position__dist_to_high_240` | 0.00604 | 0.1058 |
| 19 | `strategy_metrics__max_dd_168` | 0.00366 | 0.0687 |
| 20 | `strategy_metrics__vov_168` | 0.00337 | 0.0772 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_240` | 9.14 ⚠️ |
| `strategy_metrics__cur_dd_168` | 8.15 ⚠️ |
| `swing_position__dist_to_high_240` | 7.44 ⚠️ |
| `strategy_metrics__max_dd_72` | 6.37 ⚠️ |
| `regime__trend_strength_100` | 6.36 ⚠️ |
| `strategy_metrics__kelly_168` | 5.96 ⚠️ |
| `levels__dist_pwh` | 5.06 ⚠️ |
| `strategy_metrics__max_dd_168` | 4.91 ✅ |
| `prediction_proxy__ppx_consensus_96` | 4.71 ✅ |
| `strategy_metrics__calmar_168` | 4.27 ✅ |
| `regime__trend_strength_50` | 4.17 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.69 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.38 ✅ |
| `multi_timeframe__4h_ema_cross` | 2.40 ✅ |
| `strategy_metrics__ret_skew_168` | 2.10 ✅ |
| `momentum__cci_21` | 2.00 ✅ |
| `strategy_metrics__vov_168` | 1.87 ✅ |
| `smart_money__fvg_bull_count_50` | 1.66 ✅ |
| `time__dom_cos` | 1.23 ✅ |
| `regime__hurst_50` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.08383, top_mi=0.1248, max_vif=9.14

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

![joint_levels_dist_pwh](plots/joint_levels_dist_pwh.png)

![joint_smart_money_fvg_bull_count_50](plots/joint_smart_money_fvg_bull_count_50.png)

![joint_strategy_metrics_cur_dd_168](plots/joint_strategy_metrics_cur_dd_168.png)
