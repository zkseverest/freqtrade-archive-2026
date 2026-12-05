# Feature Lab: mp_20260523_122830_QTUM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **198**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.03606 | 0.4185 |
| 2 | `regime__trend_strength_100` | 0.01840 | 0.0228 |
| 3 | `swing_position__swing_pos_240` | 0.01468 | 0.0463 |
| 4 | `multi_timeframe__1d_trend` | 0.00704 | 0.2138 |
| 5 | `volatility__atr_ratio_200` | 0.00578 | 0.0132 |
| 6 | `trend__macd_signal` | 0.00499 | 0.0177 |
| 7 | `momentum__cci_21` | 0.00494 | 0.0136 |
| 8 | `time__dom_sin` | 0.00462 | 0.0170 |
| 9 | `returns__cum_ret_50` | 0.00419 | 0.0170 |
| 10 | `volume__cmf_20` | 0.00414 | 0.0159 |
| 11 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00379 | 0.0172 |
| 12 | `volatility__realized_vol_60` | 0.00331 | 0.0776 |
| 13 | `ichimoku__tk_spread` | 0.00287 | 0.0169 |
| 14 | `time__dow_cos` | 0.00279 | 0.0141 |
| 15 | `momentum__cci_28` | 0.00274 | 0.0154 |
| 16 | `volume__obv` | 0.00194 | 0.0816 |
| 17 | `volatility__bb_width_20` | 0.00138 | 0.0188 |
| 18 | `ichimoku__chikou_vs_cloud_top_26` | 0.00100 | 0.0165 |
| 19 | `volatility__realized_vol_10` | 0.00061 | 0.0237 |
| 20 | `returns__ret_lag_8` | 0.00044 | 0.0172 |
| 21 | `returns__ret_lag_13` | 0.00026 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 8.43 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 6.03 ⚠️ |
| `volatility__realized_vol_60` | 5.78 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 5.51 ⚠️ |
| `returns__cum_ret_50` | 5.11 ⚠️ |
| `ichimoku__chikou_vs_cloud_top_26` | 4.78 ✅ |
| `momentum__cci_21` | 4.46 ✅ |
| `trend__macd_signal` | 4.39 ✅ |
| `momentum__cci_28` | 4.00 ✅ |
| `regime__trend_strength_100` | 3.93 ✅ |
| `volatility__bb_width_20` | 3.79 ✅ |
| `volatility__realized_vol_10` | 3.22 ✅ |
| `swing_position__swing_pos_240` | 2.80 ✅ |
| `ichimoku__tk_spread` | 2.32 ✅ |
| `multi_timeframe__1d_trend` | 1.67 ✅ |
| `volume__cmf_20` | 1.54 ✅ |
| `volume__obv` | 1.17 ✅ |
| `returns__ret_lag_13` | 1.08 ✅ |
| `returns__ret_lag_8` | 1.06 ✅ |
| `time__dom_sin` | 1.04 ✅ |
| `time__dow_cos` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.03606, top_mi=0.4185, max_vif=8.43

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

![joint_regime_trend_strength_100](plots/joint_regime_trend_strength_100.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)
