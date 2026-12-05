# Feature Lab: tc_emaslope_ob_eth

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **438**
- After correlation prune: **321**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__chikou_dist` | 0.05233 | 0.2460 |
| 2 | `smart_money__fvg_bear_resist_dist` | 0.03030 | 0.1643 |
| 3 | `returns__cum_ret_50` | 0.01630 | 0.2276 |
| 4 | `prediction_proxy__ppx_consensus_96` | 0.01411 | 0.1429 |
| 5 | `swing_position__swing_pos_48` | 0.01389 | 0.2530 |
| 6 | `levels__dist_pdh` | 0.01351 | 0.2238 |
| 7 | `smart_money__eql_dist_50` | 0.01041 | 0.1620 |
| 8 | `regime__ret_skew_50` | 0.00960 | 0.1668 |
| 9 | `strategy_metrics__tail_ratio_168` | 0.00899 | 0.1433 |
| 10 | `volume__mfi_28` | 0.00670 | 0.2015 |
| 11 | `strategy_metrics__win_rate_24` | 0.00389 | 0.1527 |
| 12 | `levels__dist_pdl` | 0.00367 | 0.1572 |
| 13 | `time__dom_cos` | 0.00294 | 0.2199 |
| 14 | `strategy_metrics__max_dd_24` | 0.00240 | 0.2266 |
| 15 | `smart_money__bos_low_dist_10` | 0.00225 | 0.1421 |
| 16 | `trend__dmn_14` | 0.00193 | 0.1885 |
| 17 | `ichimoku__tk_spread` | 0.00193 | 0.1600 |
| 18 | `multi_timeframe__4h_price_vs_ema200` | 0.00158 | 0.1590 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__chikou_dist` | 9.71 ⚠️ |
| `swing_position__swing_pos_48` | 7.51 ⚠️ |
| `smart_money__eql_dist_50` | 6.26 ⚠️ |
| `volume__mfi_28` | 5.83 ⚠️ |
| `levels__dist_pdl` | 5.00 ✅ |
| `trend__dmn_14` | 4.65 ✅ |
| `ichimoku__tk_spread` | 4.65 ✅ |
| `returns__cum_ret_50` | 4.59 ✅ |
| `smart_money__fvg_bear_resist_dist` | 4.34 ✅ |
| `levels__dist_pdh` | 4.11 ✅ |
| `smart_money__bos_low_dist_10` | 2.88 ✅ |
| `prediction_proxy__ppx_consensus_96` | 2.36 ✅ |
| `strategy_metrics__tail_ratio_168` | 2.33 ✅ |
| `strategy_metrics__max_dd_24` | 2.31 ✅ |
| `strategy_metrics__win_rate_24` | 2.04 ✅ |
| `regime__ret_skew_50` | 1.78 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.77 ✅ |
| `time__dom_cos` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.05233, top_mi=0.2530, max_vif=9.71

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

![joint_ichimoku_chikou_dist](plots/joint_ichimoku_chikou_dist.png)

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)

![joint_smart_money_fvg_bear_resist_dist](plots/joint_smart_money_fvg_bear_resist_dist.png)
