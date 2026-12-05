# Feature Lab: dt_fl_compete_absret_btc

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__1d_atr_pct` | 0.05783 | 0.0542 |
| 2 | `strategy_metrics__ret_skew_72` | 0.04423 | 0.0632 |
| 3 | `time__hours_to_friday_8utc` | 0.03342 | 0.0597 |
| 4 | `impulse__atr_pct_5` | 0.02181 | 0.0630 |
| 5 | `swing_position__dist_to_low_120` | 0.02110 | 0.0565 |
| 6 | `time__dow_sin` | 0.01822 | 0.1228 |
| 7 | `strategy_metrics__calmar_168` | 0.01727 | 0.0733 |
| 8 | `regime__trend_strength_50` | 0.01521 | 0.0715 |
| 9 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01384 | 0.0724 |
| 10 | `prediction_proxy__ppx_uncertainty_96` | 0.01177 | 0.0590 |
| 11 | `levels__dist_pdh` | 0.01059 | 0.0620 |
| 12 | `volume__mfi_28` | 0.00966 | 0.0399 |
| 13 | `ichimoku__cloud_thickness` | 0.00903 | 0.0442 |
| 14 | `levels__dist_pmh` | 0.00690 | 0.0635 |
| 15 | `regime__vol_regime` | 0.00634 | 0.0467 |
| 16 | `smart_money__eql_dist_50` | 0.00612 | 0.0623 |
| 17 | `volume__vol_zscore_50` | 0.00459 | 0.0575 |
| 18 | `volatility__bb_width_50` | 0.00435 | 0.0457 |
| 19 | `swing_position__swing_pos_240` | 0.00377 | 0.0577 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `impulse__atr_pct_5` | 6.80 ⚠️ |
| `volatility__bb_width_50` | 4.10 ✅ |
| `swing_position__swing_pos_240` | 3.99 ✅ |
| `swing_position__dist_to_low_120` | 3.96 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.83 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.23 ✅ |
| `smart_money__eql_dist_50` | 3.06 ✅ |
| `volume__mfi_28` | 2.65 ✅ |
| `regime__trend_strength_50` | 2.64 ✅ |
| `levels__dist_pdh` | 2.48 ✅ |
| `strategy_metrics__calmar_168` | 2.43 ✅ |
| `regime__vol_regime` | 2.40 ✅ |
| `time__dow_sin` | 2.30 ✅ |
| `levels__dist_pmh` | 2.05 ✅ |
| `time__hours_to_friday_8utc` | 2.03 ✅ |
| `volume__vol_zscore_50` | 1.64 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.53 ✅ |
| `ichimoku__cloud_thickness` | 1.47 ✅ |
| `strategy_metrics__ret_skew_72` | 1.37 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.05783, top_mi=0.1228, max_vif=6.80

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

![joint_strategy_metrics_ret_skew_72](plots/joint_strategy_metrics_ret_skew_72.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)
