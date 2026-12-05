# Feature Lab: tc_trajshort_ib_xmr

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **302**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__cmf_50` | 0.10221 | 0.0787 |
| 2 | `prediction_proxy__ppx_uncertainty_96` | 0.04170 | 0.0540 |
| 3 | `strategy_metrics__ret_skew_168` | 0.01717 | 0.0419 |
| 4 | `impulse__range_expansion` | 0.01568 | 0.0375 |
| 5 | `microstructure__cvd_change_50` | 0.01454 | 0.0452 |
| 6 | `strategy_metrics__kelly_72` | 0.01382 | 0.0679 |
| 7 | `microstructure__cvd_rel_20` | 0.01183 | 0.0377 |
| 8 | `smart_money__ob_bear_age` | 0.01150 | 0.0626 |
| 9 | `strategy_metrics__max_dd_24` | 0.00809 | 0.0764 |
| 10 | `macd_extended__price_macd_corr_20` | 0.00677 | 0.0539 |
| 11 | `impulse__atr_pct_5` | 0.00649 | 0.0632 |
| 12 | `impulse__mom_atr_3` | 0.00528 | 0.0431 |
| 13 | `smart_money__eqh_dist_50` | 0.00497 | 0.0438 |
| 14 | `levels__dist_roll120l` | 0.00435 | 0.0432 |
| 15 | `time__is_europe` | 0.00359 | 0.0647 |
| 16 | `smart_money__ob_bull_age` | 0.00312 | 0.0415 |
| 17 | `returns__ret_lag_13` | 0.00190 | 0.0439 |
| 18 | `prediction_proxy__ppx_momentum_12` | 0.00168 | 0.0594 |
| 19 | `strategy_metrics__ret_kurt_168` | 0.00142 | 0.0428 |
| 20 | `strategy_metrics__tail_ratio_24` | 0.00135 | 0.0684 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_change_50` | 3.01 ✅ |
| `strategy_metrics__max_dd_24` | 2.69 ✅ |
| `smart_money__eqh_dist_50` | 2.45 ✅ |
| `levels__dist_roll120l` | 2.26 ✅ |
| `strategy_metrics__kelly_72` | 2.24 ✅ |
| `volume__cmf_50` | 2.11 ✅ |
| `microstructure__cvd_rel_20` | 1.80 ✅ |
| `strategy_metrics__tail_ratio_24` | 1.65 ✅ |
| `impulse__mom_atr_3` | 1.62 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.60 ✅ |
| `impulse__atr_pct_5` | 1.53 ✅ |
| `strategy_metrics__ret_skew_168` | 1.36 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.30 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.28 ✅ |
| `smart_money__ob_bear_age` | 1.21 ✅ |
| `smart_money__ob_bull_age` | 1.19 ✅ |
| `macd_extended__price_macd_corr_20` | 1.14 ✅ |
| `returns__ret_lag_13` | 1.08 ✅ |
| `time__is_europe` | 1.08 ✅ |
| `impulse__range_expansion` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.10221, top_mi=0.0787, max_vif=3.01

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

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)
