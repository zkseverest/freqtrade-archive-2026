# Feature Lab: sol_ichi_meta_h24_cusum

**Target:** `ichimoku_meta_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20230101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **518**
- After quality filter: **512**
- After correlation prune: **420**
- After MI top-N: **50**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.00586 | 0.0417 |
| 2 | `strategy_metrics__vov_168` | 0.00481 | 0.0496 |
| 3 | `strategy_metrics__ret_skew_168` | 0.00429 | 0.0788 |
| 4 | `volatility__gk_vol_30` | 0.00382 | 0.0404 |
| 5 | `strategy_metrics__vov_72` | 0.00337 | 0.0309 |
| 6 | `strategy_metrics__max_dd_72` | 0.00328 | 0.2126 |
| 7 | `levels__dist_round_c` | 0.00290 | 0.0522 |
| 8 | `strategy_metrics__max_dd_24` | 0.00258 | 0.2923 |
| 9 | `strategy_metrics__max_dd_168` | 0.00249 | 0.1477 |
| 10 | `changepoint__cusum_h3_run` | 0.00236 | 0.0219 |
| 11 | `prediction_proxy__ppx_uncertainty_96` | 0.00236 | 0.0638 |
| 12 | `multi_timeframe__4h_rsi_14` | 0.00146 | 0.3610 |
| 13 | `volatility__realized_vol_60` | 0.00117 | 0.0541 |
| 14 | `regime__ret_kurt_50` | 0.00101 | 0.0297 |
| 15 | `time__month_cos` | 0.00077 | 0.0220 |
| 16 | `changepoint__cusum_obv_rate` | 0.00042 | 0.0232 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_60` | 5.96 ⚠️ |
| `volatility__gk_vol_30` | 4.49 ✅ |
| `strategy_metrics__max_dd_24` | 3.92 ✅ |
| `strategy_metrics__max_dd_72` | 3.79 ✅ |
| `multi_timeframe__4h_rsi_14` | 3.57 ✅ |
| `strategy_metrics__max_dd_168` | 2.04 ✅ |
| `regime__ret_skew_50` | 1.83 ✅ |
| `strategy_metrics__ret_skew_168` | 1.63 ✅ |
| `strategy_metrics__vov_72` | 1.62 ✅ |
| `changepoint__cusum_obv_rate` | 1.47 ✅ |
| `strategy_metrics__vov_168` | 1.42 ✅ |
| `time__month_cos` | 1.20 ✅ |
| `regime__ret_kurt_50` | 1.14 ✅ |
| `changepoint__cusum_h3_run` | 1.11 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.08 ✅ |
| `levels__dist_round_c` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.00586, top_mi=0.3610, max_vif=5.96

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

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)

![joint_strategy_metrics_vov_168](plots/joint_strategy_metrics_vov_168.png)
