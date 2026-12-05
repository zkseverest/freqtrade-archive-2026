# Feature Lab: tc_emaslope_xmr

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__cum_ret_50` | 0.02752 | 0.2287 |
| 2 | `prediction_proxy__ppx_consensus_12` | 0.01827 | 0.2598 |
| 3 | `regime__trend_strength_50` | 0.01328 | 0.2096 |
| 4 | `smart_money__fvg_bear_resist_dist` | 0.01099 | 0.2326 |
| 5 | `levels__dist_roll24h` | 0.01005 | 0.1881 |
| 6 | `strategy_metrics__ret_skew_168` | 0.00871 | 0.2277 |
| 7 | `swing_position__swing_pos_240` | 0.00791 | 0.1985 |
| 8 | `trend__macd` | 0.00663 | 0.2475 |
| 9 | `trend__dmn_14` | 0.00622 | 0.1963 |
| 10 | `levels__dist_roll120l` | 0.00620 | 0.1960 |
| 11 | `volume__mfi_28` | 0.00609 | 0.1915 |
| 12 | `levels__dist_pdl` | 0.00438 | 0.2071 |
| 13 | `strategy_metrics__calmar_24` | 0.00392 | 0.2613 |
| 14 | `strategy_metrics__max_dd_24` | 0.00388 | 0.2930 |
| 15 | `swing_position__swing_pos_120` | 0.00355 | 0.3074 |
| 16 | `smart_money__eqh_dist_50` | 0.00338 | 0.2269 |
| 17 | `smart_money__eql_dist_50` | 0.00205 | 0.2349 |
| 18 | `momentum__willr_28` | 0.00127 | 0.2111 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__willr_28` | 9.10 ⚠️ |
| `swing_position__swing_pos_120` | 7.93 ⚠️ |
| `regime__trend_strength_50` | 7.81 ⚠️ |
| `returns__cum_ret_50` | 7.56 ⚠️ |
| `trend__macd` | 7.33 ⚠️ |
| `levels__dist_roll24h` | 6.67 ⚠️ |
| `smart_money__eql_dist_50` | 6.53 ⚠️ |
| `smart_money__eqh_dist_50` | 5.18 ⚠️ |
| `levels__dist_pdl` | 5.01 ⚠️ |
| `smart_money__fvg_bear_resist_dist` | 4.46 ✅ |
| `prediction_proxy__ppx_consensus_12` | 3.93 ✅ |
| `levels__dist_roll120l` | 3.52 ✅ |
| `trend__dmn_14` | 3.24 ✅ |
| `swing_position__swing_pos_240` | 3.22 ✅ |
| `strategy_metrics__calmar_24` | 2.54 ✅ |
| `volume__mfi_28` | 2.52 ✅ |
| `strategy_metrics__max_dd_24` | 1.96 ✅ |
| `strategy_metrics__ret_skew_168` | 1.40 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02752, top_mi=0.3074, max_vif=9.10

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

![joint_prediction_proxy_ppx_consensus_12](plots/joint_prediction_proxy_ppx_consensus_12.png)

![joint_regime_trend_strength_50](plots/joint_regime_trend_strength_50.png)

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)
