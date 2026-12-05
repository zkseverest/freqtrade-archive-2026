# Feature Lab: tc_atrratio_ob_eth

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **438**
- After correlation prune: **322**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_10` | 0.12116 | 0.1422 |
| 2 | `strategy_metrics__ret_kurt_168` | 0.08807 | 0.0884 |
| 3 | `impulse__atr_pct_5` | 0.04832 | 0.0891 |
| 4 | `volatility__atr_ratio_200` | 0.04010 | 0.1525 |
| 5 | `levels__dist_round_c` | 0.03262 | 0.1255 |
| 6 | `smart_money__fvg_bull_count_50` | 0.03066 | 0.1077 |
| 7 | `time__hours_to_friday_8utc` | 0.02768 | 0.1696 |
| 8 | `volatility__bb_width_50` | 0.02607 | 0.0773 |
| 9 | `swing_position__dist_to_high_240` | 0.02028 | 0.0788 |
| 10 | `impulse__vol_roc_3` | 0.01914 | 0.0970 |
| 11 | `strategy_metrics__calmar_72` | 0.01816 | 0.0637 |
| 12 | `microstructure__cvd_change_50` | 0.01409 | 0.0898 |
| 13 | `momentum__rsi_21` | 0.01305 | 0.0708 |
| 14 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01255 | 0.1357 |
| 15 | `regime__trend_strength_100` | 0.01225 | 0.0770 |
| 16 | `volatility__realized_vol_30` | 0.01154 | 0.1548 |
| 17 | `prediction_proxy__ppx_consensus_96` | 0.00822 | 0.0670 |
| 18 | `sequence_patterns__trend_structure_10` | 0.00774 | 0.0601 |
| 19 | `volume__cmf_50` | 0.00768 | 0.0673 |
| 20 | `strategy_metrics__vov_168` | 0.00711 | 0.0589 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_change_50` | 2.77 ✅ |
| `momentum__rsi_21` | 2.12 ✅ |
| `regime__trend_strength_100` | 2.06 ✅ |
| `strategy_metrics__calmar_72` | 1.93 ✅ |
| `prediction_proxy__ppx_consensus_96` | 1.91 ✅ |
| `volume__cmf_50` | 1.75 ✅ |
| `smart_money__fvg_bull_count_50` | 1.70 ✅ |
| `volatility__atr_ratio_200` | 1.39 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.37 ✅ |
| `sequence_patterns__trend_structure_10` | 1.31 ✅ |
| `swing_position__dist_to_high_240` | 1.21 ✅ |
| `volatility__realized_vol_10` | 1.20 ✅ |
| `impulse__atr_pct_5` | 1.20 ✅ |
| `volatility__realized_vol_30` | 1.13 ✅ |
| `volatility__bb_width_50` | 1.11 ✅ |
| `strategy_metrics__vov_168` | 1.09 ✅ |
| `time__hours_to_friday_8utc` | 1.06 ✅ |
| `levels__dist_round_c` | 1.03 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.03 ✅ |
| `impulse__vol_roc_3` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.12116, top_mi=0.1696, max_vif=2.77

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

![joint_impulse_atr_pct_5](plots/joint_impulse_atr_pct_5.png)

![joint_strategy_metrics_ret_kurt_168](plots/joint_strategy_metrics_ret_kurt_168.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
