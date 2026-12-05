# Feature Lab: dtd_pp_bbw_eth

**Target:** `bb_width_change` {'bb_period': 20, 'bb_std': 2.0, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__bb_width_20` | 0.43304 | 0.2776 |
| 2 | `multi_timeframe__4h_atr_pct` | 0.12261 | 0.1421 |
| 3 | `volatility__bb_width_50` | 0.02776 | 0.1109 |
| 4 | `time__hours_to_friday_8utc` | 0.02721 | 0.1560 |
| 5 | `momentum__cci_21` | 0.02561 | 0.2545 |
| 6 | `multi_timeframe__4h_adx` | 0.01825 | 0.0887 |
| 7 | `impulse__atr_pct_5` | 0.01634 | 0.0944 |
| 8 | `swing_position__swing_pos_240` | 0.01628 | 0.0769 |
| 9 | `macd_extended__price_macd_corr_20` | 0.01550 | 0.1535 |
| 10 | `macd_extended__macd_zscore_50` | 0.01492 | 0.1600 |
| 11 | `microstructure__cvd_change_50` | 0.01173 | 0.0788 |
| 12 | `time__dow_sin` | 0.01161 | 0.1141 |
| 13 | `regime__choppiness_14` | 0.00916 | 0.0799 |
| 14 | `volatility__atr_ratio_200` | 0.00817 | 0.0804 |
| 15 | `volume__obv_change_10` | 0.00793 | 0.1212 |
| 16 | `prediction_proxy__ppx_flip_rate_12` | 0.00779 | 0.0791 |
| 17 | `swing_position__dist_to_low_16` | 0.00765 | 0.1038 |
| 18 | `volatility__realized_vol_30` | 0.00753 | 0.0987 |
| 19 | `strategy_metrics__max_dd_24` | 0.00723 | 0.1001 |
| 20 | `momentum__cci_14` | 0.00542 | 0.1544 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__max_dd_24` | 8.37 ⚠️ |
| `volatility__realized_vol_30` | 6.90 ⚠️ |
| `volatility__atr_ratio_200` | 6.89 ⚠️ |
| `impulse__atr_pct_5` | 5.87 ⚠️ |
| `volatility__bb_width_20` | 5.73 ⚠️ |
| `volatility__bb_width_50` | 5.46 ⚠️ |
| `momentum__cci_21` | 4.60 ✅ |
| `multi_timeframe__4h_atr_pct` | 4.49 ✅ |
| `momentum__cci_14` | 4.27 ✅ |
| `macd_extended__macd_zscore_50` | 3.56 ✅ |
| `regime__choppiness_14` | 2.72 ✅ |
| `microstructure__cvd_change_50` | 2.46 ✅ |
| `time__dow_sin` | 2.19 ✅ |
| `swing_position__swing_pos_240` | 2.12 ✅ |
| `time__hours_to_friday_8utc` | 1.99 ✅ |
| `swing_position__dist_to_low_16` | 1.93 ✅ |
| `macd_extended__price_macd_corr_20` | 1.77 ✅ |
| `multi_timeframe__4h_adx` | 1.66 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 1.58 ✅ |
| `volume__obv_change_10` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.43304, top_mi=0.2776, max_vif=8.37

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
