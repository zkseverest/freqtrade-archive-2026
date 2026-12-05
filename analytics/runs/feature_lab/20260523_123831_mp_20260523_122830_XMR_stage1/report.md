# Feature Lab: mp_20260523_122830_XMR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hour_cos` | 0.03022 | 0.0171 |
| 2 | `regime__ret_kurt_50` | 0.01204 | 0.0239 |
| 3 | `regime__trend_strength_100` | 0.00794 | 0.0242 |
| 4 | `swing_position__dist_to_high_240` | 0.00561 | 0.0130 |
| 5 | `volume__obv` | 0.00434 | 0.0592 |
| 6 | `volatility__bb_width_20` | 0.00394 | 0.0140 |
| 7 | `volatility__bb_width_50` | 0.00317 | 0.0249 |
| 8 | `regime__choppiness_14` | 0.00244 | 0.0131 |
| 9 | `multi_timeframe__4h_ema_dist_20` | 0.00211 | 0.4035 |
| 10 | `multi_timeframe__4h_adx` | 0.00205 | 0.3998 |
| 11 | `volume__eom_14` | 0.00182 | 0.0148 |
| 12 | `sequence_patterns__hl_count_5` | 0.00116 | 0.0110 |
| 13 | `volume__cmf_50` | 0.00073 | 0.0131 |
| 14 | `returns__autocorr_1_50` | 0.00050 | 0.0101 |
| 15 | `volatility__gk_vol_30` | 0.00014 | 0.0302 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__gk_vol_30` | 3.94 ✅ |
| `volatility__bb_width_20` | 3.75 ✅ |
| `multi_timeframe__4h_ema_dist_20` | 3.51 ✅ |
| `volatility__bb_width_50` | 3.41 ✅ |
| `regime__trend_strength_100` | 2.83 ✅ |
| `volume__eom_14` | 1.99 ✅ |
| `swing_position__dist_to_high_240` | 1.90 ✅ |
| `regime__choppiness_14` | 1.64 ✅ |
| `volume__cmf_50` | 1.52 ✅ |
| `regime__ret_kurt_50` | 1.42 ✅ |
| `multi_timeframe__4h_adx` | 1.37 ✅ |
| `sequence_patterns__hl_count_5` | 1.15 ✅ |
| `returns__autocorr_1_50` | 1.13 ✅ |
| `volume__obv` | 1.12 ✅ |
| `time__hour_cos` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.03022, top_mi=0.4035, max_vif=3.94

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_regime_trend_strength_100](plots/joint_regime_trend_strength_100.png)

![joint_time_hour_cos](plots/joint_time_hour_cos.png)
