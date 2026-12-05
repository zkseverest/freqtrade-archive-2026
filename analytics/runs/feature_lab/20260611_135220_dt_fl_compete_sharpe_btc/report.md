# Feature Lab: dt_fl_compete_sharpe_btc

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__win_rate_168` | 0.09386 | 0.0328 |
| 2 | `swing_position__dist_to_high_240` | 0.00780 | 0.0734 |
| 3 | `levels__dist_pwh` | 0.00747 | 0.0413 |
| 4 | `momentum__cci_14` | 0.00584 | 0.0322 |
| 5 | `time__hours_to_friday_8utc` | 0.00573 | 0.0644 |
| 6 | `volume__cmf_50` | 0.00453 | 0.0351 |
| 7 | `returns__ret_lag_1` | 0.00418 | 0.0375 |
| 8 | `swing_position__swing_pos_120` | 0.00383 | 0.0395 |
| 9 | `levels__dist_pmh` | 0.00363 | 0.0885 |
| 10 | `sequence_patterns__dir_signature_8` | 0.00279 | 0.0486 |
| 11 | `impulse__wick_exhaustion_up` | 0.00224 | 0.0557 |
| 12 | `impulse__vol_accel` | 0.00189 | 0.0371 |
| 13 | `strategy_metrics__ret_kurt_168` | 0.00092 | 0.0353 |
| 14 | `time__is_europe` | 0.00040 | 0.0325 |
| 15 | `time__is_asia` | 0.00015 | 0.0383 |
| 16 | `returns__cum_ret_50` | 0.00010 | 0.0620 |
| 17 | `swing_position__dist_to_high_16` | 0.00002 | 0.0408 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_240` | 4.11 ✅ |
| `levels__dist_pwh` | 3.69 ✅ |
| `swing_position__swing_pos_120` | 3.46 ✅ |
| `returns__cum_ret_50` | 2.79 ✅ |
| `volume__cmf_50` | 2.02 ✅ |
| `swing_position__dist_to_high_16` | 1.50 ✅ |
| `levels__dist_pmh` | 1.49 ✅ |
| `momentum__cci_14` | 1.46 ✅ |
| `strategy_metrics__win_rate_168` | 1.30 ✅ |
| `time__is_europe` | 1.30 ✅ |
| `time__is_asia` | 1.27 ✅ |
| `time__hours_to_friday_8utc` | 1.14 ✅ |
| `returns__ret_lag_1` | 1.09 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.09 ✅ |
| `sequence_patterns__dir_signature_8` | 1.08 ✅ |
| `impulse__vol_accel` | 1.06 ✅ |
| `impulse__wick_exhaustion_up` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.09386, top_mi=0.0885, max_vif=4.11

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

![joint_strategy_metrics_win_rate_168](plots/joint_strategy_metrics_win_rate_168.png)

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)
