# Feature Lab: atr_hit_21_btc_1h_noms

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **135**
- After quality filter: **135**
- After correlation prune: **94**
- After MI top-N: **40**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_rsi_14` | 0.75620 | 0.4101 |
| 2 | `multi_timeframe__1d_ema_dist_20` | 0.21272 | 0.2097 |
| 3 | `swing_position__swing_pos_120` | 0.03178 | 0.0134 |
| 4 | `trend__ema_spread_50_200` | 0.02322 | 0.0314 |
| 5 | `volatility__realized_vol_30` | 0.00963 | 0.0520 |
| 6 | `momentum__cci_28` | 0.00960 | 0.0210 |
| 7 | `time__dow_sin` | 0.00530 | 0.0279 |
| 8 | `regime__ret_kurt_50` | 0.00520 | 0.0395 |
| 9 | `trend__macd` | 0.00448 | 0.0098 |
| 10 | `trend__adx_28` | 0.00425 | 0.0097 |
| 11 | `multi_timeframe__1d_trend` | 0.00420 | 0.2072 |
| 12 | `regime__vol_regime` | 0.00302 | 0.0314 |
| 13 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00188 | 0.0143 |
| 14 | `volatility__realized_vol_60` | 0.00180 | 0.0673 |
| 15 | `swing_position__dist_to_low_48` | 0.00118 | 0.0170 |
| 16 | `regime__hurst_50` | 0.00088 | 0.0190 |
| 17 | `multi_timeframe__1d_atr_pct` | 0.00087 | 0.2046 |
| 18 | `volatility__bb_width_50` | 0.00078 | 0.0311 |
| 19 | `swing_position__dist_to_high_120` | 0.00060 | 0.0117 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.48 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 8.22 ⚠️ |
| `swing_position__swing_pos_120` | 7.30 ⚠️ |
| `volatility__realized_vol_60` | 7.22 ⚠️ |
| `volatility__realized_vol_30` | 7.00 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 5.99 ⚠️ |
| `multi_timeframe__1d_trend` | 5.71 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.61 ⚠️ |
| `trend__ema_spread_50_200` | 5.53 ⚠️ |
| `volatility__bb_width_50` | 5.15 ⚠️ |
| `swing_position__dist_to_high_120` | 4.80 ✅ |
| `trend__macd` | 3.54 ✅ |
| `swing_position__dist_to_low_48` | 3.33 ✅ |
| `momentum__cci_28` | 2.64 ✅ |
| `trend__adx_28` | 2.02 ✅ |
| `regime__vol_regime` | 1.93 ✅ |
| `time__dow_sin` | 1.49 ✅ |
| `regime__ret_kurt_50` | 1.30 ✅ |
| `regime__hurst_50` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.75620, top_mi=0.4101, max_vif=8.48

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

![joint_multi_timeframe_1d_ema_dist_20](plots/joint_multi_timeframe_1d_ema_dist_20.png)

![joint_multi_timeframe_4h_rsi_14](plots/joint_multi_timeframe_4h_rsi_14.png)

![joint_swing_position_swing_pos_120](plots/joint_swing_position_swing_pos_120.png)
