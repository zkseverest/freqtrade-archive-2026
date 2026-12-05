# Feature Lab: dtd_pp_bbw_xrp

**Target:** `bb_width_change` {'bb_period': 20, 'bb_std': 2.0, 'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__cci_21` | 0.10858 | 0.2950 |
| 2 | `volatility__bb_width_20` | 0.06624 | 0.3030 |
| 3 | `time__hours_to_friday_8utc` | 0.03210 | 0.0949 |
| 4 | `sequence_patterns__trend_structure_20` | 0.02303 | 0.0826 |
| 5 | `prediction_proxy__ppx_uncertainty_48` | 0.01699 | 0.0794 |
| 6 | `momentum__cci_28` | 0.01495 | 0.2455 |
| 7 | `prediction_proxy__ppx_momentum_96` | 0.01275 | 0.0893 |
| 8 | `macd_extended__hist_energy_20` | 0.01005 | 0.1394 |
| 9 | `prediction_proxy__ppx_consensus_12` | 0.00912 | 0.1842 |
| 10 | `trend__adx_28` | 0.00909 | 0.0770 |
| 11 | `volume__eom_14` | 0.00667 | 0.1726 |
| 12 | `prediction_proxy__ppx_momentum_12` | 0.00573 | 0.0878 |
| 13 | `regime__ret_skew_50` | 0.00515 | 0.0866 |
| 14 | `prediction_proxy__ppx_flip_rate_48` | 0.00458 | 0.1063 |
| 15 | `prediction_proxy__ppx_consensus_96` | 0.00404 | 0.1014 |
| 16 | `strategy_metrics__vov_24` | 0.00330 | 0.1294 |
| 17 | `strategy_metrics__cur_dd_24` | 0.00319 | 0.1136 |
| 18 | `volatility__bb_width_50` | 0.00318 | 0.0951 |
| 19 | `strategy_metrics__tail_ratio_24` | 0.00303 | 0.0898 |
| 20 | `momentum__roc_20` | 0.00291 | 0.2084 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_24` | 9.50 ⚠️ |
| `volatility__bb_width_50` | 6.89 ⚠️ |
| `momentum__roc_20` | 6.60 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 6.55 ⚠️ |
| `volatility__bb_width_20` | 5.88 ⚠️ |
| `momentum__cci_28` | 4.88 ✅ |
| `macd_extended__hist_energy_20` | 4.86 ✅ |
| `momentum__cci_21` | 4.70 ✅ |
| `prediction_proxy__ppx_momentum_96` | 3.38 ✅ |
| `volume__eom_14` | 3.35 ✅ |
| `sequence_patterns__trend_structure_20` | 2.94 ✅ |
| `strategy_metrics__vov_24` | 2.68 ✅ |
| `strategy_metrics__tail_ratio_24` | 2.50 ✅ |
| `trend__adx_28` | 1.96 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.92 ✅ |
| `prediction_proxy__ppx_consensus_96` | 1.69 ✅ |
| `regime__ret_skew_50` | 1.29 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.28 ✅ |
| `prediction_proxy__ppx_flip_rate_48` | 1.19 ✅ |
| `time__hours_to_friday_8utc` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.10858, top_mi=0.3030, max_vif=9.50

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

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)
