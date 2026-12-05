# Feature Lab: dt_pp_absret_aave

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__ret_skew_72` | 0.02541 | 0.1014 |
| 2 | `speed__move_speed_atr_12` | 0.02012 | 0.0295 |
| 3 | `regime__ret_skew_50` | 0.01834 | 0.0500 |
| 4 | `levels__dist_pwh` | 0.01403 | 0.0400 |
| 5 | `strategy_metrics__kelly_72` | 0.01308 | 0.0284 |
| 6 | `sequence_patterns__lh_count_20` | 0.00969 | 0.0404 |
| 7 | `impulse__vol_accel` | 0.00851 | 0.0375 |
| 8 | `regime__choppiness_28` | 0.00564 | 0.0272 |
| 9 | `sequence_patterns__hl_count_20` | 0.00505 | 0.1059 |
| 10 | `macd_extended__divergence_5` | 0.00414 | 0.0359 |
| 11 | `strategy_metrics__tail_ratio_24` | 0.00327 | 0.0439 |
| 12 | `volume__eom_14` | 0.00276 | 0.0446 |
| 13 | `strategy_metrics__ret_skew_168` | 0.00274 | 0.0440 |
| 14 | `trend__adx_14` | 0.00150 | 0.0404 |
| 15 | `multi_timeframe__1d_trend` | 0.00100 | 0.0637 |
| 16 | `ichimoku__cloud_thickness` | 0.00091 | 0.0278 |
| 17 | `returns__cum_ret_50` | 0.00068 | 0.0346 |
| 18 | `impulse__mom_atr_5` | 0.00049 | 0.0492 |
| 19 | `regime__ret_kurt_50` | 0.00038 | 0.0421 |
| 20 | `time__dow_sin` | 0.00037 | 0.0296 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__ret_skew_72` | 3.81 ✅ |
| `regime__ret_skew_50` | 3.29 ✅ |
| `returns__cum_ret_50` | 2.69 ✅ |
| `strategy_metrics__kelly_72` | 2.57 ✅ |
| `levels__dist_pwh` | 2.10 ✅ |
| `sequence_patterns__hl_count_20` | 2.04 ✅ |
| `strategy_metrics__ret_skew_168` | 1.98 ✅ |
| `sequence_patterns__lh_count_20` | 1.98 ✅ |
| `regime__choppiness_28` | 1.95 ✅ |
| `strategy_metrics__tail_ratio_24` | 1.79 ✅ |
| `trend__adx_14` | 1.53 ✅ |
| `multi_timeframe__1d_trend` | 1.43 ✅ |
| `volume__eom_14` | 1.43 ✅ |
| `speed__move_speed_atr_12` | 1.34 ✅ |
| `regime__ret_kurt_50` | 1.29 ✅ |
| `impulse__mom_atr_5` | 1.14 ✅ |
| `time__dow_sin` | 1.13 ✅ |
| `ichimoku__cloud_thickness` | 1.12 ✅ |
| `macd_extended__divergence_5` | 1.11 ✅ |
| `impulse__vol_accel` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02541, top_mi=0.1059, max_vif=3.81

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_speed_move_speed_atr_12](plots/joint_speed_move_speed_atr_12.png)

![joint_strategy_metrics_ret_skew_72](plots/joint_strategy_metrics_ret_skew_72.png)
