# Feature Lab: eth_A_multitraj_h12

**Target:** `multi_trajectory` {'horizon': 12, 'mode': 'return'}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **508**
- After quality filter: **506**
- After correlation prune: **409**
- After MI top-N: **40**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__1d_atr_pct` | 0.11840 | 0.1967 |
| 2 | `volume__obv` | 0.03927 | 0.1600 |
| 3 | `multi_timeframe__4h_adx` | 0.02660 | 0.1310 |
| 4 | `strategy_metrics__max_dd_24` | 0.02029 | 0.1474 |
| 5 | `strategy_metrics__max_dd_72` | 0.01946 | 0.1630 |
| 6 | `strategy_metrics__cur_dd_168` | 0.01491 | 0.0934 |
| 7 | `volatility__realized_vol_30` | 0.00739 | 0.1389 |
| 8 | `strategy_metrics__vov_72` | 0.00610 | 0.0856 |
| 9 | `multi_timeframe__1d_ema_dist_20` | 0.00534 | 0.2155 |
| 10 | `regime__ret_skew_50` | 0.00512 | 0.1088 |
| 11 | `strategy_metrics__ret_skew_168` | 0.00474 | 0.1859 |
| 12 | `strategy_metrics__tail_ratio_24` | 0.00255 | 0.0841 |
| 13 | `strategy_metrics__max_dd_168` | 0.00060 | 0.1564 |
| 14 | `trend__adx_28` | 0.00013 | 0.0841 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_168` | 6.13 ⚠️ |
| `strategy_metrics__max_dd_72` | 4.60 ✅ |
| `strategy_metrics__max_dd_24` | 4.15 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 4.13 ✅ |
| `strategy_metrics__max_dd_168` | 3.66 ✅ |
| `volatility__realized_vol_30` | 3.46 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.38 ✅ |
| `trend__adx_28` | 2.11 ✅ |
| `multi_timeframe__4h_adx` | 1.99 ✅ |
| `regime__ret_skew_50` | 1.67 ✅ |
| `strategy_metrics__ret_skew_168` | 1.64 ✅ |
| `strategy_metrics__vov_72` | 1.57 ✅ |
| `strategy_metrics__tail_ratio_24` | 1.40 ✅ |
| `volume__obv` | 1.33 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.11840, top_mi=0.2155, max_vif=6.13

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_volume_obv](plots/joint_volume_obv.png)
