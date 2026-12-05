# Feature Lab: tc_regimepers_xrp

**Target:** `regime_persistence` {'ema_fast': 50, 'ema_slow': 200, 'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__mfi_14` | 0.06699 | 0.0536 |
| 2 | `swing_position__swing_pos_240` | 0.04969 | 0.0740 |
| 3 | `prediction_proxy__ppx_consensus_96` | 0.03728 | 0.0930 |
| 4 | `speed__move_efficiency_24` | 0.01561 | 0.0579 |
| 5 | `regime__ret_skew_50` | 0.01356 | 0.0804 |
| 6 | `prediction_proxy__ppx_momentum_12` | 0.00661 | 0.0541 |
| 7 | `strategy_metrics__kelly_168` | 0.00603 | 0.0631 |
| 8 | `strategy_metrics__calmar_168` | 0.00543 | 0.0804 |
| 9 | `swing_position__dist_to_high_240` | 0.00475 | 0.0909 |
| 10 | `impulse__mom_atr_3` | 0.00413 | 0.0564 |
| 11 | `prediction_proxy__ppx_uncertainty_12` | 0.00402 | 0.0618 |
| 12 | `multi_timeframe__1d_trend` | 0.00363 | 0.0800 |
| 13 | `regime__trend_strength_50` | 0.00288 | 0.0547 |
| 14 | `smart_money__eqh_count_50` | 0.00226 | 0.0576 |
| 15 | `strategy_metrics__ret_skew_72` | 0.00204 | 0.0727 |
| 16 | `levels__dist_pmh` | 0.00196 | 0.0600 |
| 17 | `sequence_patterns__same_dir_count_5` | 0.00148 | 0.0543 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__kelly_168` | 5.25 ⚠️ |
| `swing_position__swing_pos_240` | 4.77 ✅ |
| `strategy_metrics__calmar_168` | 4.60 ✅ |
| `multi_timeframe__1d_trend` | 3.75 ✅ |
| `levels__dist_pmh` | 3.20 ✅ |
| `prediction_proxy__ppx_consensus_96` | 2.91 ✅ |
| `regime__ret_skew_50` | 2.63 ✅ |
| `regime__trend_strength_50` | 2.48 ✅ |
| `strategy_metrics__ret_skew_72` | 2.37 ✅ |
| `swing_position__dist_to_high_240` | 2.27 ✅ |
| `speed__move_efficiency_24` | 1.65 ✅ |
| `prediction_proxy__ppx_uncertainty_12` | 1.54 ✅ |
| `volume__mfi_14` | 1.35 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.15 ✅ |
| `impulse__mom_atr_3` | 1.15 ✅ |
| `smart_money__eqh_count_50` | 1.10 ✅ |
| `sequence_patterns__same_dir_count_5` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.06699, top_mi=0.0930, max_vif=5.25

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

![joint_prediction_proxy_ppx_consensus_96](plots/joint_prediction_proxy_ppx_consensus_96.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
