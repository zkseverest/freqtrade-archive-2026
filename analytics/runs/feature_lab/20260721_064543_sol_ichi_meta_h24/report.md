# Feature Lab: sol_ichi_meta_h24

**Target:** `ichimoku_meta_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20230101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **472**
- After quality filter: **466**
- After correlation prune: **374**
- After MI top-N: **50**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.00626 | 0.0414 |
| 2 | `prediction_proxy__ppx_uncertainty_96` | 0.00375 | 0.0648 |
| 3 | `levels__dist_round_c` | 0.00271 | 0.0538 |
| 4 | `strategy_metrics__max_dd_24` | 0.00264 | 0.2942 |
| 5 | `volatility__realized_vol_60` | 0.00249 | 0.0539 |
| 6 | `strategy_metrics__max_dd_168` | 0.00241 | 0.1509 |
| 7 | `regime__ret_kurt_50` | 0.00234 | 0.0293 |
| 8 | `strategy_metrics__ret_skew_168` | 0.00213 | 0.0784 |
| 9 | `strategy_metrics__tail_ratio_168` | 0.00131 | 0.3291 |
| 10 | `strategy_metrics__vov_168` | 0.00115 | 0.0497 |
| 11 | `multi_timeframe__4h_price_vs_ema200` | 0.00099 | 0.3621 |
| 12 | `multi_timeframe__4h_rsi_14` | 0.00089 | 0.3628 |
| 13 | `volatility__gk_vol_30` | 0.00075 | 0.0397 |
| 14 | `multi_timeframe__1d_atr_pct` | 0.00015 | 0.2874 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__gk_vol_30` | 4.51 ✅ |
| `volatility__realized_vol_60` | 4.25 ✅ |
| `strategy_metrics__max_dd_24` | 3.92 ✅ |
| `multi_timeframe__4h_rsi_14` | 3.91 ✅ |
| `strategy_metrics__max_dd_168` | 3.21 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.69 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 2.66 ✅ |
| `regime__ret_skew_50` | 1.80 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.68 ✅ |
| `strategy_metrics__ret_skew_168` | 1.60 ✅ |
| `strategy_metrics__vov_168` | 1.37 ✅ |
| `regime__ret_kurt_50` | 1.14 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.06 ✅ |
| `levels__dist_round_c` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00626, top_mi=0.3628, max_vif=4.51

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

![joint_levels_dist_round_c](plots/joint_levels_dist_round_c.png)

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)
