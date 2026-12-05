# Feature Lab: tc_emaslope_ib_xmr

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **302**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__cum_ret_50` | 0.01514 | 0.1424 |
| 2 | `smart_money__fvg_bull_support_dist` | 0.01474 | 0.2393 |
| 3 | `trend__adx_28` | 0.01130 | 0.1244 |
| 4 | `strategy_metrics__cur_dd_24` | 0.01121 | 0.1384 |
| 5 | `strategy_metrics__kelly_24` | 0.01079 | 0.2456 |
| 6 | `levels__dist_pwh` | 0.00961 | 0.1498 |
| 7 | `regime__trend_strength_50` | 0.00959 | 0.1681 |
| 8 | `volume__eom_14` | 0.00933 | 0.1946 |
| 9 | `smart_money__ob_bull_dist` | 0.00872 | 0.2064 |
| 10 | `strategy_metrics__kelly_72` | 0.00832 | 0.1822 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00710 | 0.1471 |
| 12 | `trend__macd` | 0.00554 | 0.1910 |
| 13 | `smart_money__eql_dist_50` | 0.00518 | 0.1596 |
| 14 | `prediction_proxy__ppx_consensus_12` | 0.00418 | 0.2408 |
| 15 | `momentum__stoch_d_21` | 0.00309 | 0.2447 |
| 16 | `levels__dist_pdh` | 0.00304 | 0.1512 |
| 17 | `strategy_metrics__calmar_24` | 0.00278 | 0.2009 |
| 18 | `multi_timeframe__4h_rsi_14` | 0.00227 | 0.1277 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.44 ⚠️ |
| `regime__trend_strength_50` | 7.09 ⚠️ |
| `trend__macd` | 6.40 ⚠️ |
| `strategy_metrics__kelly_24` | 5.23 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 5.06 ⚠️ |
| `returns__cum_ret_50` | 4.76 ✅ |
| `momentum__stoch_d_21` | 4.30 ✅ |
| `smart_money__fvg_bull_support_dist` | 4.29 ✅ |
| `levels__dist_pdh` | 4.19 ✅ |
| `strategy_metrics__kelly_72` | 3.75 ✅ |
| `strategy_metrics__calmar_24` | 3.16 ✅ |
| `volume__eom_14` | 3.06 ✅ |
| `smart_money__eql_dist_50` | 2.87 ✅ |
| `strategy_metrics__cur_dd_24` | 2.63 ✅ |
| `levels__dist_pwh` | 1.79 ✅ |
| `trend__adx_28` | 1.45 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.33 ✅ |
| `smart_money__ob_bull_dist` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01514, top_mi=0.2456, max_vif=8.44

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

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)

![joint_smart_money_fvg_bull_support_dist](plots/joint_smart_money_fvg_bull_support_dist.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)
