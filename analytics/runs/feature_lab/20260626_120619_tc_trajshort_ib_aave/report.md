# Feature Lab: tc_trajshort_ib_aave

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_adx` | 0.04615 | 0.0623 |
| 2 | `impulse__vol_spike_3` | 0.03815 | 0.0475 |
| 3 | `strategy_metrics__vov_168` | 0.03224 | 0.0412 |
| 4 | `strategy_metrics__win_rate_72` | 0.02580 | 0.0830 |
| 5 | `levels__dist_round_c` | 0.02555 | 0.0826 |
| 6 | `microstructure__cvd_rel_20` | 0.02050 | 0.0341 |
| 7 | `strategy_metrics__cur_dd_168` | 0.01673 | 0.0344 |
| 8 | `smart_money__fvg_bull_support_dist` | 0.01537 | 0.0618 |
| 9 | `impulse__atr_spike_5_20` | 0.01278 | 0.0318 |
| 10 | `macd_extended__bars_since_macd_zero_cross` | 0.01115 | 0.1213 |
| 11 | `strategy_metrics__max_dd_24` | 0.00855 | 0.0669 |
| 12 | `impulse__ema5_slope` | 0.00801 | 0.0435 |
| 13 | `strategy_metrics__ret_kurt_24` | 0.00692 | 0.0346 |
| 14 | `strategy_metrics__max_dd_168` | 0.00687 | 0.0475 |
| 15 | `prediction_proxy__ppx_consensus_48` | 0.00661 | 0.0343 |
| 16 | `sequence_patterns__hl_count_20` | 0.00654 | 0.1004 |
| 17 | `momentum__roc_20` | 0.00586 | 0.0430 |
| 18 | `momentum__cci_28` | 0.00546 | 0.0364 |
| 19 | `strategy_metrics__win_rate_24` | 0.00479 | 0.0332 |
| 20 | `smart_money__fvg_bear_count_10` | 0.00434 | 0.0688 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_rel_20` | 4.49 ✅ |
| `momentum__roc_20` | 4.40 ✅ |
| `strategy_metrics__cur_dd_168` | 3.82 ✅ |
| `strategy_metrics__win_rate_24` | 3.38 ✅ |
| `prediction_proxy__ppx_consensus_48` | 2.96 ✅ |
| `smart_money__fvg_bull_support_dist` | 2.95 ✅ |
| `strategy_metrics__max_dd_24` | 2.94 ✅ |
| `impulse__ema5_slope` | 2.13 ✅ |
| `sequence_patterns__hl_count_20` | 2.07 ✅ |
| `strategy_metrics__win_rate_72` | 2.00 ✅ |
| `strategy_metrics__max_dd_168` | 1.87 ✅ |
| `strategy_metrics__vov_168` | 1.58 ✅ |
| `momentum__cci_28` | 1.56 ✅ |
| `multi_timeframe__4h_adx` | 1.40 ✅ |
| `smart_money__fvg_bear_count_10` | 1.27 ✅ |
| `impulse__atr_spike_5_20` | 1.21 ✅ |
| `strategy_metrics__ret_kurt_24` | 1.16 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.12 ✅ |
| `impulse__vol_spike_3` | 1.09 ✅ |
| `levels__dist_round_c` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04615, top_mi=0.1213, max_vif=4.49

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

![joint_impulse_vol_spike_3](plots/joint_impulse_vol_spike_3.png)

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_strategy_metrics_vov_168](plots/joint_strategy_metrics_vov_168.png)
