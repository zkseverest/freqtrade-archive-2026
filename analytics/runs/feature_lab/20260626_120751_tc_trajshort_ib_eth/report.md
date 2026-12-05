# Feature Lab: tc_trajshort_ib_eth

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **306**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_consensus_48` | 0.02836 | 0.0938 |
| 2 | `impulse__wick_exhaustion_dn` | 0.01812 | 0.0312 |
| 3 | `microstructure__cvd_change_50` | 0.01633 | 0.0803 |
| 4 | `microstructure__cvd_change_20` | 0.01324 | 0.0639 |
| 5 | `strategy_metrics__cur_dd_72` | 0.01126 | 0.0668 |
| 6 | `regime__ret_kurt_50` | 0.01036 | 0.0495 |
| 7 | `returns__logret_lag_2` | 0.00595 | 0.0562 |
| 8 | `impulse__ema5_slope` | 0.00589 | 0.0451 |
| 9 | `sequence_patterns__dir_signature_8` | 0.00553 | 0.0471 |
| 10 | `smart_money__bos_high_dist_10` | 0.00548 | 0.0414 |
| 11 | `prediction_proxy__ppx_flip_rate_12` | 0.00536 | 0.0462 |
| 12 | `returns__ret_lag_1` | 0.00412 | 0.0369 |
| 13 | `strategy_metrics__ret_skew_24` | 0.00360 | 0.1069 |
| 14 | `strategy_metrics__calmar_168` | 0.00342 | 0.0387 |
| 15 | `smart_money__fvg_bear_count_30` | 0.00340 | 0.0996 |
| 16 | `strategy_metrics__cur_dd_24` | 0.00338 | 0.0603 |
| 17 | `volume__mfi_14` | 0.00234 | 0.0664 |
| 18 | `sequence_patterns__bear_streak` | 0.00233 | 0.0337 |
| 19 | `impulse__accel_5` | 0.00215 | 0.0443 |
| 20 | `microstructure__lower_wick_ratio` | 0.00208 | 0.0387 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_change_20` | 2.73 ✅ |
| `strategy_metrics__cur_dd_24` | 2.12 ✅ |
| `strategy_metrics__cur_dd_72` | 1.98 ✅ |
| `prediction_proxy__ppx_consensus_48` | 1.98 ✅ |
| `volume__mfi_14` | 1.82 ✅ |
| `microstructure__cvd_change_50` | 1.80 ✅ |
| `smart_money__bos_high_dist_10` | 1.57 ✅ |
| `impulse__ema5_slope` | 1.57 ✅ |
| `strategy_metrics__ret_skew_24` | 1.22 ✅ |
| `smart_money__fvg_bear_count_30` | 1.21 ✅ |
| `sequence_patterns__bear_streak` | 1.13 ✅ |
| `sequence_patterns__dir_signature_8` | 1.13 ✅ |
| `strategy_metrics__calmar_168` | 1.10 ✅ |
| `microstructure__lower_wick_ratio` | 1.07 ✅ |
| `impulse__wick_exhaustion_dn` | 1.05 ✅ |
| `returns__logret_lag_2` | 1.04 ✅ |
| `impulse__accel_5` | 1.04 ✅ |
| `returns__ret_lag_1` | 1.03 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 1.02 ✅ |
| `regime__ret_kurt_50` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02836, top_mi=0.1069, max_vif=2.73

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

![joint_impulse_wick_exhaustion_dn](plots/joint_impulse_wick_exhaustion_dn.png)

![joint_microstructure_cvd_change_50](plots/joint_microstructure_cvd_change_50.png)

![joint_prediction_proxy_ppx_consensus_48](plots/joint_prediction_proxy_ppx_consensus_48.png)
