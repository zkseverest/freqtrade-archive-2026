# Feature Lab: mp_20260523_122830_ADA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **190**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.01682 | 0.0325 |
| 2 | `time__dom_sin` | 0.00819 | 0.0241 |
| 3 | `multi_timeframe__4h_adx` | 0.00800 | 0.4133 |
| 4 | `multi_timeframe__1d_trend` | 0.00777 | 0.2005 |
| 5 | `volatility__realized_vol_10` | 0.00747 | 0.0120 |
| 6 | `trend__ema_spread_50_200` | 0.00663 | 0.0354 |
| 7 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00647 | 0.0122 |
| 8 | `macd_extended__hist_energy_20` | 0.00452 | 0.0217 |
| 9 | `swing_position__swing_pos_48` | 0.00384 | 0.0120 |
| 10 | `swing_position__dist_to_low_240` | 0.00369 | 0.0186 |
| 11 | `multi_timeframe__4h_ema_dist_20` | 0.00260 | 0.4260 |
| 12 | `regime__choppiness_28` | 0.00251 | 0.0140 |
| 13 | `sequence_patterns__lh_count_5` | 0.00223 | 0.0193 |
| 14 | `returns__cum_ret_50` | 0.00218 | 0.0196 |
| 15 | `volatility__bb_width_20` | 0.00214 | 0.0131 |
| 16 | `ichimoku__chikou_vs_cloud_top_26` | 0.00180 | 0.0125 |
| 17 | `volatility__atr_ratio_200` | 0.00177 | 0.0128 |
| 18 | `momentum__stoch_k_21` | 0.00131 | 0.0176 |
| 19 | `ichimoku__tk_spread` | 0.00117 | 0.0125 |
| 20 | `volatility__bb_width_50` | 0.00097 | 0.0276 |
| 21 | `macd_extended__macd_zscore_50` | 0.00077 | 0.0166 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_ema_dist_20` | 7.79 ⚠️ |
| `volatility__atr_ratio_200` | 7.41 ⚠️ |
| `macd_extended__macd_zscore_50` | 6.51 ⚠️ |
| `returns__cum_ret_50` | 5.98 ⚠️ |
| `swing_position__swing_pos_48` | 5.55 ⚠️ |
| `macd_extended__hist_energy_20` | 4.83 ✅ |
| `volatility__bb_width_50` | 4.71 ✅ |
| `trend__ema_spread_50_200` | 4.70 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 4.68 ✅ |
| `volatility__bb_width_20` | 4.45 ✅ |
| `momentum__stoch_k_21` | 4.40 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 4.01 ✅ |
| `volatility__realized_vol_10` | 2.75 ✅ |
| `ichimoku__tk_spread` | 2.69 ✅ |
| `multi_timeframe__1d_trend` | 2.44 ✅ |
| `regime__ret_skew_50` | 1.71 ✅ |
| `multi_timeframe__4h_adx` | 1.69 ✅ |
| `sequence_patterns__lh_count_5` | 1.64 ✅ |
| `regime__choppiness_28` | 1.59 ✅ |
| `swing_position__dist_to_low_240` | 1.37 ✅ |
| `time__dom_sin` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01682, top_mi=0.4260, max_vif=7.79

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)
