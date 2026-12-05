# Feature Lab: dtb_pp_extrema_xmr

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_momentum_24` | 0.01819 | 0.1864 |
| 2 | `momentum__willr_14` | 0.01683 | 0.1393 |
| 3 | `impulse__rsi_5_slope` | 0.01451 | 0.0921 |
| 4 | `trend__macd_hist` | 0.01430 | 0.1699 |
| 5 | `ichimoku__chikou_dist` | 0.00975 | 0.1050 |
| 6 | `momentum__roc_10` | 0.00936 | 0.2510 |
| 7 | `smart_money__fvg_bear_resist_dist` | 0.00861 | 0.0956 |
| 8 | `volume__eom_14` | 0.00747 | 0.1692 |
| 9 | `sequence_patterns__hl_count_20` | 0.00590 | 0.1027 |
| 10 | `sequence_patterns__dir_signature_8` | 0.00472 | 0.0941 |
| 11 | `sequence_patterns__hl_count_10` | 0.00402 | 0.1702 |
| 12 | `smart_money__eql_dist_50` | 0.00385 | 0.0976 |
| 13 | `volume__mfi_14` | 0.00331 | 0.1532 |
| 14 | `strategy_metrics__cur_dd_24` | 0.00171 | 0.1026 |
| 15 | `strategy_metrics__calmar_24` | 0.00145 | 0.0914 |
| 16 | `sequence_patterns__lh_count_20` | 0.00111 | 0.0946 |
| 17 | `momentum__roc_20` | 0.00089 | 0.1290 |
| 18 | `sequence_patterns__bullish_share_8` | 0.00046 | 0.1213 |
| 19 | `prediction_proxy__ppx_consensus_12` | 0.00040 | 0.1664 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `prediction_proxy__ppx_consensus_12` | 7.43 ⚠️ |
| `momentum__roc_10` | 6.99 ⚠️ |
| `momentum__roc_20` | 5.96 ⚠️ |
| `momentum__willr_14` | 5.68 ⚠️ |
| `prediction_proxy__ppx_momentum_24` | 5.60 ⚠️ |
| `ichimoku__chikou_dist` | 5.24 ⚠️ |
| `trend__macd_hist` | 4.93 ✅ |
| `smart_money__fvg_bear_resist_dist` | 4.35 ✅ |
| `sequence_patterns__hl_count_10` | 3.90 ✅ |
| `sequence_patterns__bullish_share_8` | 3.87 ✅ |
| `sequence_patterns__hl_count_20` | 3.75 ✅ |
| `smart_money__eql_dist_50` | 3.74 ✅ |
| `volume__eom_14` | 3.36 ✅ |
| `volume__mfi_14` | 3.33 ✅ |
| `strategy_metrics__calmar_24` | 3.25 ✅ |
| `impulse__rsi_5_slope` | 2.92 ✅ |
| `strategy_metrics__cur_dd_24` | 2.60 ✅ |
| `sequence_patterns__lh_count_20` | 2.43 ✅ |
| `sequence_patterns__dir_signature_8` | 2.42 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01819, top_mi=0.2510, max_vif=7.43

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

![joint_impulse_rsi_5_slope](plots/joint_impulse_rsi_5_slope.png)

![joint_momentum_willr_14](plots/joint_momentum_willr_14.png)

![joint_prediction_proxy_ppx_momentum_24](plots/joint_prediction_proxy_ppx_momentum_24.png)
