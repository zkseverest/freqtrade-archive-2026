# Feature Lab: dt_pp_sharpe_eth

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__max_dd_72` | 0.01097 | 0.0820 |
| 2 | `swing_position__swing_pos_48` | 0.00905 | 0.0553 |
| 3 | `multi_timeframe__4h_adx` | 0.00883 | 0.1235 |
| 4 | `volume__obv` | 0.00748 | 0.0838 |
| 5 | `smart_money__bos_low_dist_10` | 0.00706 | 0.0520 |
| 6 | `strategy_metrics__win_rate_24` | 0.00587 | 0.0801 |
| 7 | `strategy_metrics__tail_ratio_168` | 0.00436 | 0.0602 |
| 8 | `smart_money__bos_high_dist_10` | 0.00351 | 0.0657 |
| 9 | `smart_money__fvg_bull_support_dist` | 0.00274 | 0.0505 |
| 10 | `time__month_cos` | 0.00160 | 0.0506 |
| 11 | `strategy_metrics__cur_dd_168` | 0.00141 | 0.0540 |
| 12 | `momentum__rsi_7` | 0.00134 | 0.0530 |
| 13 | `volume__cmf_20` | 0.00014 | 0.0738 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_7` | 9.48 ⚠️ |
| `strategy_metrics__cur_dd_168` | 6.34 ⚠️ |
| `swing_position__swing_pos_48` | 4.84 ✅ |
| `strategy_metrics__max_dd_72` | 4.19 ✅ |
| `smart_money__bos_high_dist_10` | 3.68 ✅ |
| `smart_money__bos_low_dist_10` | 3.45 ✅ |
| `smart_money__fvg_bull_support_dist` | 2.93 ✅ |
| `strategy_metrics__tail_ratio_168` | 2.03 ✅ |
| `multi_timeframe__4h_adx` | 1.68 ✅ |
| `volume__cmf_20` | 1.64 ✅ |
| `strategy_metrics__win_rate_24` | 1.62 ✅ |
| `time__month_cos` | 1.37 ✅ |
| `volume__obv` | 1.33 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01097, top_mi=0.1235, max_vif=9.48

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_strategy_metrics_max_dd_72](plots/joint_strategy_metrics_max_dd_72.png)

![joint_swing_position_swing_pos_48](plots/joint_swing_position_swing_pos_48.png)
