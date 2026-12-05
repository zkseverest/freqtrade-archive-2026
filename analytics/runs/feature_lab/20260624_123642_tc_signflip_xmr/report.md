# Feature Lab: tc_signflip_xmr

**Target:** `sign_flip_rate` {'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_20` | 0.03583 | 0.0698 |
| 2 | `multi_timeframe__1d_trend` | 0.02701 | 0.1634 |
| 3 | `prediction_proxy__ppx_momentum_96` | 0.02400 | 0.0993 |
| 4 | `regime__trend_strength_100` | 0.01835 | 0.0929 |
| 5 | `strategy_metrics__vov_168` | 0.01578 | 0.1076 |
| 6 | `prediction_proxy__ppx_uncertainty_96` | 0.01292 | 0.1022 |
| 7 | `trend__dmp_28` | 0.01221 | 0.0800 |
| 8 | `strategy_metrics__max_dd_24` | 0.01033 | 0.1335 |
| 9 | `levels__dist_round_c` | 0.00865 | 0.1041 |
| 10 | `strategy_metrics__kelly_24` | 0.00713 | 0.1094 |
| 11 | `strategy_metrics__max_dd_72` | 0.00641 | 0.2246 |
| 12 | `prediction_proxy__ppx_momentum_12` | 0.00587 | 0.0949 |
| 13 | `multi_timeframe__4h_adx` | 0.00540 | 0.1276 |
| 14 | `time__dow_sin` | 0.00507 | 0.0700 |
| 15 | `levels__dist_pmh` | 0.00278 | 0.0881 |
| 16 | `strategy_metrics__ret_skew_72` | 0.00209 | 0.0778 |
| 17 | `strategy_metrics__cur_dd_72` | 0.00190 | 0.1321 |
| 18 | `sequence_patterns__lh_count_20` | 0.00190 | 0.1127 |
| 19 | `prediction_proxy__ppx_uncertainty_24` | 0.00188 | 0.0875 |
| 20 | `returns__logret_lag_5` | 0.00185 | 0.1153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_72` | 6.72 ⚠️ |
| `strategy_metrics__max_dd_24` | 4.27 ✅ |
| `strategy_metrics__max_dd_72` | 3.59 ✅ |
| `regime__trend_strength_100` | 3.37 ✅ |
| `prediction_proxy__ppx_momentum_96` | 3.33 ✅ |
| `multi_timeframe__4h_adx` | 3.33 ✅ |
| `trend__dmp_28` | 3.29 ✅ |
| `strategy_metrics__kelly_24` | 3.04 ✅ |
| `multi_timeframe__1d_trend` | 2.49 ✅ |
| `levels__dist_pmh` | 2.43 ✅ |
| `sequence_patterns__lh_count_20` | 1.87 ✅ |
| `microstructure__cvd_change_20` | 1.78 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.75 ✅ |
| `strategy_metrics__vov_168` | 1.63 ✅ |
| `prediction_proxy__ppx_uncertainty_24` | 1.33 ✅ |
| `returns__logret_lag_5` | 1.31 ✅ |
| `levels__dist_round_c` | 1.23 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.17 ✅ |
| `strategy_metrics__ret_skew_72` | 1.15 ✅ |
| `time__dow_sin` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03583, top_mi=0.2246, max_vif=6.72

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

![joint_microstructure_cvd_change_20](plots/joint_microstructure_cvd_change_20.png)

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_prediction_proxy_ppx_momentum_96](plots/joint_prediction_proxy_ppx_momentum_96.png)
