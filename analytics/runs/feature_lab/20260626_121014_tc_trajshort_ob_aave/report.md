# Feature Lab: tc_trajshort_ob_aave

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_pwh` | 0.04334 | 0.0913 |
| 2 | `strategy_metrics__tail_ratio_72` | 0.02896 | 0.1141 |
| 3 | `volatility__bb_width_20` | 0.02649 | 0.0776 |
| 4 | `strategy_metrics__vov_72` | 0.01623 | 0.0636 |
| 5 | `multi_timeframe__4h_adx` | 0.01440 | 0.0586 |
| 6 | `multi_timeframe__4h_rsi_14` | 0.00981 | 0.0597 |
| 7 | `trend__macd` | 0.00916 | 0.0532 |
| 8 | `volume__obv` | 0.00882 | 0.0656 |
| 9 | `ichimoku__chikou_vs_cloud_top_26` | 0.00854 | 0.0693 |
| 10 | `smart_money__fvg_bear_count_30` | 0.00827 | 0.0827 |
| 11 | `speed__move_efficiency_24` | 0.00821 | 0.0634 |
| 12 | `trend__adx_28` | 0.00769 | 0.0449 |
| 13 | `regime__trend_strength_50` | 0.00748 | 0.0503 |
| 14 | `swing_position__dist_to_low_240` | 0.00733 | 0.0675 |
| 15 | `macd_extended__hist_energy_20` | 0.00718 | 0.0637 |
| 16 | `strategy_metrics__kelly_168` | 0.00666 | 0.0529 |
| 17 | `prediction_proxy__ppx_momentum_96` | 0.00609 | 0.1156 |
| 18 | `strategy_metrics__calmar_72` | 0.00446 | 0.0618 |
| 19 | `strategy_metrics__ret_skew_72` | 0.00367 | 0.0612 |
| 20 | `strategy_metrics__ret_skew_168` | 0.00359 | 0.1304 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.66 ⚠️ |
| `regime__trend_strength_50` | 4.27 ✅ |
| `strategy_metrics__calmar_72` | 3.86 ✅ |
| `strategy_metrics__kelly_168` | 3.15 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 3.03 ✅ |
| `trend__macd` | 3.02 ✅ |
| `multi_timeframe__4h_adx` | 2.50 ✅ |
| `levels__dist_pwh` | 2.30 ✅ |
| `trend__adx_28` | 2.25 ✅ |
| `strategy_metrics__tail_ratio_72` | 2.02 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.60 ✅ |
| `smart_money__fvg_bear_count_30` | 1.41 ✅ |
| `volume__obv` | 1.35 ✅ |
| `swing_position__dist_to_low_240` | 1.32 ✅ |
| `strategy_metrics__ret_skew_72` | 1.25 ✅ |
| `macd_extended__hist_energy_20` | 1.25 ✅ |
| `strategy_metrics__ret_skew_168` | 1.22 ✅ |
| `volatility__bb_width_20` | 1.13 ✅ |
| `strategy_metrics__vov_72` | 1.11 ✅ |
| `speed__move_efficiency_24` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04334, top_mi=0.1304, max_vif=8.66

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

![joint_strategy_metrics_tail_ratio_72](plots/joint_strategy_metrics_tail_ratio_72.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)
