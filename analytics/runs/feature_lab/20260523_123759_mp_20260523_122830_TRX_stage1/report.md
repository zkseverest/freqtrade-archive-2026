# Feature Lab: mp_20260523_122830_TRX_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **223**
- After correlation prune: **186**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_sin` | 0.01882 | 0.0212 |
| 2 | `ichimoku__senkou_a_vs_b` | 0.01868 | 0.0256 |
| 3 | `volume__obv` | 0.01208 | 0.0208 |
| 4 | `regime__ret_kurt_50` | 0.01173 | 0.0337 |
| 5 | `momentum__cci_28` | 0.01068 | 0.0130 |
| 6 | `multi_timeframe__1d_atr_pct` | 0.00610 | 0.1839 |
| 7 | `microstructure__cvd_change_20` | 0.00525 | 0.0149 |
| 8 | `multi_timeframe__1d_trend` | 0.00452 | 0.1907 |
| 9 | `volatility__realized_vol_10` | 0.00442 | 0.0210 |
| 10 | `momentum__stoch_k_21` | 0.00326 | 0.0100 |
| 11 | `volatility__bb_width_20` | 0.00323 | 0.0115 |
| 12 | `volume__vol_ratio_20` | 0.00265 | 0.0192 |
| 13 | `time__month_cos` | 0.00196 | 0.0142 |
| 14 | `regime__vol_regime` | 0.00182 | 0.0116 |
| 15 | `volatility__bb_width_50` | 0.00152 | 0.0203 |
| 16 | `returns__logret_lag_8` | 0.00106 | 0.0158 |
| 17 | `sequence_patterns__range_expansion_10_50` | 0.00104 | 0.0135 |
| 18 | `regime__ret_skew_50` | 0.00059 | 0.0300 |
| 19 | `returns__logret_lag_5` | 0.00019 | 0.0151 |
| 20 | `regime__trend_strength_100` | 0.00008 | 0.0190 |
| 21 | `microstructure__lower_wick_ratio` | 0.00003 | 0.0153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_10` | 6.17 ⚠️ |
| `regime__vol_regime` | 5.22 ⚠️ |
| `multi_timeframe__1d_trend` | 4.76 ✅ |
| `time__month_cos` | 3.67 ✅ |
| `sequence_patterns__range_expansion_10_50` | 3.01 ✅ |
| `volatility__bb_width_20` | 2.85 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.81 ✅ |
| `volatility__bb_width_50` | 2.29 ✅ |
| `volume__obv` | 2.08 ✅ |
| `momentum__cci_28` | 2.03 ✅ |
| `regime__trend_strength_100` | 1.95 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.73 ✅ |
| `microstructure__cvd_change_20` | 1.59 ✅ |
| `momentum__stoch_k_21` | 1.57 ✅ |
| `regime__ret_skew_50` | 1.17 ✅ |
| `regime__ret_kurt_50` | 1.14 ✅ |
| `volume__vol_ratio_20` | 1.09 ✅ |
| `time__dom_sin` | 1.08 ✅ |
| `returns__logret_lag_5` | 1.07 ✅ |
| `returns__logret_lag_8` | 1.06 ✅ |
| `microstructure__lower_wick_ratio` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01882, top_mi=0.1907, max_vif=6.17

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

![joint_ichimoku_senkou_a_vs_b](plots/joint_ichimoku_senkou_a_vs_b.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)

![joint_volume_obv](plots/joint_volume_obv.png)
