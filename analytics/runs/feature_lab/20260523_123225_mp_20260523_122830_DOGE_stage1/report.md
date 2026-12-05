# Feature Lab: mp_20260523_122830_DOGE_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **224**
- After correlation prune: **187**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv_change_50` | 0.01647 | 0.0167 |
| 2 | `multi_timeframe__1d_atr_pct` | 0.01402 | 0.2265 |
| 3 | `ichimoku__chikou_vs_cloud_top_26` | 0.01241 | 0.0160 |
| 4 | `volatility__bb_width_50` | 0.01216 | 0.0145 |
| 5 | `time__dom_sin` | 0.01194 | 0.0230 |
| 6 | `ichimoku__tk_spread` | 0.01159 | 0.0296 |
| 7 | `macd_extended__macd_zscore_50` | 0.00552 | 0.0124 |
| 8 | `volume__cmf_50` | 0.00506 | 0.0172 |
| 9 | `regime__ret_kurt_50` | 0.00502 | 0.0313 |
| 10 | `multi_timeframe__4h_price_vs_ema200` | 0.00487 | 0.4345 |
| 11 | `time__hours_to_friday_8utc` | 0.00482 | 0.0159 |
| 12 | `momentum__cci_28` | 0.00440 | 0.0144 |
| 13 | `time__dow_sin` | 0.00431 | 0.0191 |
| 14 | `multi_timeframe__4h_atr_pct` | 0.00399 | 0.4360 |
| 15 | `swing_position__dist_to_low_120` | 0.00348 | 0.0159 |
| 16 | `momentum__cci_21` | 0.00296 | 0.0153 |
| 17 | `volatility__atr_ratio_200` | 0.00292 | 0.0127 |
| 18 | `multi_timeframe__4h_adx` | 0.00180 | 0.4324 |
| 19 | `regime__choppiness_28` | 0.00178 | 0.0252 |
| 20 | `returns__cum_ret_50` | 0.00167 | 0.0140 |
| 21 | `regime__trend_strength_50` | 0.00114 | 0.0244 |
| 22 | `trend__adx_28` | 0.00094 | 0.0146 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 8.24 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 7.69 ⚠️ |
| `returns__cum_ret_50` | 7.60 ⚠️ |
| `regime__trend_strength_50` | 6.60 ⚠️ |
| `momentum__cci_28` | 6.23 ⚠️ |
| `ichimoku__chikou_vs_cloud_top_26` | 5.25 ⚠️ |
| `volatility__bb_width_50` | 4.68 ✅ |
| `momentum__cci_21` | 4.57 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 4.39 ✅ |
| `volatility__atr_ratio_200` | 4.32 ✅ |
| `macd_extended__macd_zscore_50` | 3.81 ✅ |
| `trend__adx_28` | 3.26 ✅ |
| `multi_timeframe__4h_adx` | 2.67 ✅ |
| `regime__choppiness_28` | 2.52 ✅ |
| `swing_position__dist_to_low_120` | 2.25 ✅ |
| `time__dow_sin` | 2.11 ✅ |
| `time__hours_to_friday_8utc` | 1.97 ✅ |
| `ichimoku__tk_spread` | 1.85 ✅ |
| `volume__cmf_50` | 1.67 ✅ |
| `regime__ret_kurt_50` | 1.34 ✅ |
| `time__dom_sin` | 1.14 ✅ |
| `volume__obv_change_50` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01647, top_mi=0.4360, max_vif=8.24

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

![joint_ichimoku_chikou_vs_cloud_top_26](plots/joint_ichimoku_chikou_vs_cloud_top_26.png)

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
