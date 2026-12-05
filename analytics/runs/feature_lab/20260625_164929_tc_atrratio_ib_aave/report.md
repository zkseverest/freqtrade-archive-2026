# Feature Lab: tc_atrratio_ib_aave

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.09383 | 0.1621 |
| 2 | `volatility__realized_vol_30` | 0.08236 | 0.0919 |
| 3 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.05220 | 0.0871 |
| 4 | `momentum__rsi_21` | 0.04212 | 0.0771 |
| 5 | `levels__dist_pml` | 0.03621 | 0.0666 |
| 6 | `swing_position__dist_to_low_240` | 0.02808 | 0.0735 |
| 7 | `volatility__realized_vol_10` | 0.02542 | 0.0969 |
| 8 | `regime__vol_regime` | 0.02284 | 0.0585 |
| 9 | `momentum__cci_14` | 0.02053 | 0.0565 |
| 10 | `time__is_sunday` | 0.01550 | 0.0968 |
| 11 | `strategy_metrics__win_rate_72` | 0.01475 | 0.1059 |
| 12 | `impulse__atr_pct_5` | 0.01245 | 0.0890 |
| 13 | `levels__dist_pwh` | 0.01083 | 0.0574 |
| 14 | `sequence_patterns__hh_count_20` | 0.01043 | 0.0898 |
| 15 | `impulse__vol_roc_3` | 0.00964 | 0.0566 |
| 16 | `volatility__bb_width_50` | 0.00858 | 0.0767 |
| 17 | `multi_timeframe__4h_price_vs_ema200` | 0.00796 | 0.1056 |
| 18 | `volatility__realized_vol_60` | 0.00688 | 0.0764 |
| 19 | `levels__dist_frac_h` | 0.00454 | 0.0566 |
| 20 | `sequence_patterns__hl_count_20` | 0.00431 | 0.0540 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_10` | 4.61 ✅ |
| `momentum__rsi_21` | 4.22 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.77 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.76 ✅ |
| `impulse__atr_pct_5` | 3.18 ✅ |
| `levels__dist_pwh` | 2.54 ✅ |
| `volatility__realized_vol_30` | 2.40 ✅ |
| `levels__dist_frac_h` | 2.31 ✅ |
| `sequence_patterns__hh_count_20` | 2.20 ✅ |
| `volatility__realized_vol_60` | 2.07 ✅ |
| `sequence_patterns__hl_count_20` | 2.07 ✅ |
| `levels__dist_pml` | 1.84 ✅ |
| `momentum__cci_14` | 1.78 ✅ |
| `volatility__bb_width_50` | 1.56 ✅ |
| `regime__vol_regime` | 1.54 ✅ |
| `strategy_metrics__win_rate_72` | 1.39 ✅ |
| `swing_position__dist_to_low_240` | 1.37 ✅ |
| `time__is_sunday` | 1.25 ✅ |
| `time__hours_to_friday_8utc` | 1.16 ✅ |
| `impulse__vol_roc_3` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.09383, top_mi=0.1621, max_vif=4.61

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

![joint_multi_timeframe_1d_vs_1h_atr_ratio](plots/joint_multi_timeframe_1d_vs_1h_atr_ratio.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
