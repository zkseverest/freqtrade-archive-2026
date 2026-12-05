# Feature Lab: tc_atrratio_ob_aave

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.02874 | 0.1420 |
| 2 | `impulse__atr_pct_5` | 0.02767 | 0.1038 |
| 3 | `volatility__realized_vol_30` | 0.02574 | 0.1067 |
| 4 | `regime__vol_regime` | 0.01317 | 0.0815 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01115 | 0.1796 |
| 6 | `levels__dist_pwh` | 0.00925 | 0.0881 |
| 7 | `volatility__bb_width_20` | 0.00903 | 0.0883 |
| 8 | `levels__dist_pwl` | 0.00848 | 0.0894 |
| 9 | `ichimoku__chikou_vs_cloud_top_26` | 0.00764 | 0.1121 |
| 10 | `swing_position__dist_to_low_120` | 0.00737 | 0.0815 |
| 11 | `macd_extended__hist_energy_20` | 0.00721 | 0.0647 |
| 12 | `impulse__wick_exhaustion_up` | 0.00586 | 0.0639 |
| 13 | `strategy_metrics__vov_168` | 0.00568 | 0.0784 |
| 14 | `macd_extended__macd_zscore_50` | 0.00558 | 0.1402 |
| 15 | `volatility__atr_ratio_200` | 0.00402 | 0.0920 |
| 16 | `smart_money__fvg_bull_count_50` | 0.00379 | 0.0727 |
| 17 | `levels__dist_pml` | 0.00252 | 0.0588 |
| 18 | `momentum__rsi_21` | 0.00191 | 0.0964 |
| 19 | `multi_timeframe__4h_rsi_14` | 0.00175 | 0.0653 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 6.93 ⚠️ |
| `volatility__atr_ratio_200` | 6.60 ⚠️ |
| `macd_extended__macd_zscore_50` | 5.15 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 5.04 ⚠️ |
| `impulse__atr_pct_5` | 4.40 ✅ |
| `momentum__rsi_21` | 4.14 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 4.04 ✅ |
| `volatility__realized_vol_30` | 3.95 ✅ |
| `levels__dist_pwh` | 3.47 ✅ |
| `volatility__bb_width_20` | 2.83 ✅ |
| `swing_position__dist_to_low_120` | 2.52 ✅ |
| `macd_extended__hist_energy_20` | 2.36 ✅ |
| `levels__dist_pwl` | 2.12 ✅ |
| `strategy_metrics__vov_168` | 2.02 ✅ |
| `regime__vol_regime` | 1.92 ✅ |
| `smart_money__fvg_bull_count_50` | 1.66 ✅ |
| `levels__dist_pml` | 1.52 ✅ |
| `time__hours_to_friday_8utc` | 1.22 ✅ |
| `impulse__wick_exhaustion_up` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02874, top_mi=0.1796, max_vif=6.93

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

![joint_impulse_atr_pct_5](plots/joint_impulse_atr_pct_5.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
