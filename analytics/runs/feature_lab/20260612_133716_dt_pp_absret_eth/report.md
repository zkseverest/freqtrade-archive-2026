# Feature Lab: dt_pp_absret_eth

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__cci_21` | 0.11002 | 0.1146 |
| 2 | `time__hours_to_friday_8utc` | 0.03100 | 0.0584 |
| 3 | `volatility__realized_vol_10` | 0.02510 | 0.0668 |
| 4 | `volatility__bb_width_50` | 0.02431 | 0.0581 |
| 5 | `multi_timeframe__4h_adx` | 0.02210 | 0.0981 |
| 6 | `multi_timeframe__1d_atr_pct` | 0.01691 | 0.0454 |
| 7 | `macd_extended__hist_acceleration` | 0.01306 | 0.0545 |
| 8 | `macd_extended__macd_zscore_50` | 0.00951 | 0.0489 |
| 9 | `strategy_metrics__cur_dd_72` | 0.00597 | 0.0673 |
| 10 | `strategy_metrics__ret_skew_168` | 0.00590 | 0.0954 |
| 11 | `trend__macd` | 0.00587 | 0.0408 |
| 12 | `strategy_metrics__win_rate_24` | 0.00520 | 0.0529 |
| 13 | `microstructure__lower_wick_ratio` | 0.00502 | 0.0575 |
| 14 | `time__is_sunday` | 0.00458 | 0.0552 |
| 15 | `swing_position__dist_to_low_8` | 0.00358 | 0.0430 |
| 16 | `returns__ret_lag_8` | 0.00309 | 0.0652 |
| 17 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00285 | 0.0832 |
| 18 | `regime__choppiness_28` | 0.00273 | 0.0628 |
| 19 | `returns__ret_lag_5` | 0.00266 | 0.0465 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_72` | 9.49 ⚠️ |
| `trend__macd` | 5.76 ⚠️ |
| `macd_extended__macd_zscore_50` | 5.37 ⚠️ |
| `ichimoku__chikou_vs_cloud_bot_26` | 3.95 ✅ |
| `volatility__bb_width_50` | 3.29 ✅ |
| `volatility__realized_vol_10` | 2.14 ✅ |
| `momentum__cci_21` | 1.82 ✅ |
| `strategy_metrics__win_rate_24` | 1.74 ✅ |
| `regime__choppiness_28` | 1.64 ✅ |
| `swing_position__dist_to_low_8` | 1.52 ✅ |
| `multi_timeframe__4h_adx` | 1.52 ✅ |
| `macd_extended__hist_acceleration` | 1.42 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.34 ✅ |
| `strategy_metrics__ret_skew_168` | 1.32 ✅ |
| `time__is_sunday` | 1.31 ✅ |
| `microstructure__lower_wick_ratio` | 1.19 ✅ |
| `time__hours_to_friday_8utc` | 1.18 ✅ |
| `returns__ret_lag_8` | 1.15 ✅ |
| `returns__ret_lag_5` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.11002, top_mi=0.1146, max_vif=9.49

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

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
