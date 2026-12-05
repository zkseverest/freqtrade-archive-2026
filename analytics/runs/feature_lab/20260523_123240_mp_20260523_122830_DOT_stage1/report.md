# Feature Lab: mp_20260523_122830_DOT_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **191**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.02353 | 0.4207 |
| 2 | `swing_position__dist_to_low_240` | 0.01947 | 0.0229 |
| 3 | `regime__trend_strength_20` | 0.01605 | 0.0136 |
| 4 | `multi_timeframe__1d_trend` | 0.01088 | 0.2178 |
| 5 | `time__hours_to_friday_8utc` | 0.00965 | 0.0217 |
| 6 | `volume__obv` | 0.00872 | 0.0790 |
| 7 | `swing_position__dist_to_high_240` | 0.00828 | 0.0141 |
| 8 | `regime__ret_skew_50` | 0.00434 | 0.0412 |
| 9 | `momentum__stoch_k_21` | 0.00397 | 0.0171 |
| 10 | `volatility__atr_ratio_200` | 0.00369 | 0.0184 |
| 11 | `returns__cum_ret_50` | 0.00339 | 0.0245 |
| 12 | `volatility__realized_vol_30` | 0.00331 | 0.0411 |
| 13 | `regime__choppiness_28` | 0.00272 | 0.0162 |
| 14 | `ichimoku__cloud_thickness` | 0.00177 | 0.0146 |
| 15 | `ichimoku__tk_spread` | 0.00142 | 0.0155 |
| 16 | `swing_position__swing_pos_48` | 0.00139 | 0.0186 |
| 17 | `swing_position__dist_to_high_120` | 0.00094 | 0.0151 |
| 18 | `volume__cmf_50` | 0.00031 | 0.0170 |
| 19 | `trend__ema_spread_50_200` | 0.00015 | 0.0385 |
| 20 | `volatility__realized_vol_10` | 0.00008 | 0.0256 |
| 21 | `ichimoku__chikou_vs_cloud_top_26` | 0.00008 | 0.0190 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__chikou_vs_cloud_top_26` | 7.60 ⚠️ |
| `returns__cum_ret_50` | 7.47 ⚠️ |
| `volatility__realized_vol_30` | 5.65 ⚠️ |
| `swing_position__swing_pos_48` | 5.65 ⚠️ |
| `trend__ema_spread_50_200` | 5.45 ⚠️ |
| `swing_position__dist_to_high_120` | 5.21 ⚠️ |
| `volatility__atr_ratio_200` | 4.57 ✅ |
| `regime__trend_strength_20` | 4.44 ✅ |
| `multi_timeframe__4h_atr_pct` | 4.14 ✅ |
| `momentum__stoch_k_21` | 3.92 ✅ |
| `swing_position__dist_to_high_240` | 3.51 ✅ |
| `volatility__realized_vol_10` | 2.86 ✅ |
| `ichimoku__tk_spread` | 2.81 ✅ |
| `volume__cmf_50` | 2.31 ✅ |
| `multi_timeframe__1d_trend` | 2.27 ✅ |
| `regime__ret_skew_50` | 1.64 ✅ |
| `swing_position__dist_to_low_240` | 1.59 ✅ |
| `ichimoku__cloud_thickness` | 1.47 ✅ |
| `volume__obv` | 1.36 ✅ |
| `regime__choppiness_28` | 1.25 ✅ |
| `time__hours_to_friday_8utc` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02353, top_mi=0.4207, max_vif=7.60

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

![joint_regime_trend_strength_20](plots/joint_regime_trend_strength_20.png)

![joint_swing_position_dist_to_low_240](plots/joint_swing_position_dist_to_low_240.png)
