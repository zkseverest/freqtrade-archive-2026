# Feature Lab: eth_A_fwdsharpe_h12

**Target:** `forward_sharpe` {'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **508**
- After quality filter: **506**
- After correlation prune: **409**
- After MI top-N: **40**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__1d_atr_pct` | 0.04035 | 0.0952 |
| 2 | `regime__trend_strength_50` | 0.01555 | 0.0581 |
| 3 | `trend__macd` | 0.01541 | 0.0485 |
| 4 | `strategy_metrics__vov_72` | 0.01118 | 0.0541 |
| 5 | `strategy_metrics__max_dd_72` | 0.01084 | 0.0891 |
| 6 | `strategy_metrics__max_dd_24` | 0.00990 | 0.0681 |
| 7 | `prediction_proxy__ppx_consensus_48` | 0.00903 | 0.0460 |
| 8 | `multi_timeframe__1d_ema_dist_20` | 0.00810 | 0.1109 |
| 9 | `multi_timeframe__4h_adx` | 0.00752 | 0.0768 |
| 10 | `strategy_metrics__ret_skew_168` | 0.00682 | 0.1168 |
| 11 | `volatility__realized_vol_60` | 0.00531 | 0.0712 |
| 12 | `volatility__realized_vol_30` | 0.00464 | 0.0739 |
| 13 | `strategy_metrics__ret_skew_72` | 0.00451 | 0.0798 |
| 14 | `multi_timeframe__4h_rsi_14` | 0.00277 | 0.0533 |
| 15 | `strategy_metrics__tail_ratio_168` | 0.00244 | 0.0899 |
| 16 | `volume__obv` | 0.00171 | 0.0864 |
| 17 | `regime__ret_skew_50` | 0.00147 | 0.0685 |
| 18 | `levels__dist_pml` | 0.00010 | 0.0478 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 9.40 ⚠️ |
| `regime__trend_strength_50` | 7.98 ⚠️ |
| `strategy_metrics__max_dd_24` | 7.25 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 6.65 ⚠️ |
| `volatility__realized_vol_60` | 6.24 ⚠️ |
| `strategy_metrics__max_dd_72` | 5.08 ⚠️ |
| `volatility__realized_vol_30` | 4.95 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.84 ✅ |
| `trend__macd` | 4.34 ✅ |
| `prediction_proxy__ppx_consensus_48` | 4.12 ✅ |
| `strategy_metrics__ret_skew_72` | 3.40 ✅ |
| `levels__dist_pml` | 3.26 ✅ |
| `regime__ret_skew_50` | 3.05 ✅ |
| `strategy_metrics__tail_ratio_168` | 2.80 ✅ |
| `strategy_metrics__ret_skew_168` | 1.88 ✅ |
| `strategy_metrics__vov_72` | 1.73 ✅ |
| `multi_timeframe__4h_adx` | 1.53 ✅ |
| `volume__obv` | 1.50 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.04035, top_mi=0.1168, max_vif=9.40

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

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_regime_trend_strength_50](plots/joint_regime_trend_strength_50.png)

![joint_trend_macd](plots/joint_trend_macd.png)
