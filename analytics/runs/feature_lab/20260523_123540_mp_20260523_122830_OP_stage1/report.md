# Feature Lab: mp_20260523_122830_OP_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **190**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_kurt_50` | 0.00711 | 0.0278 |
| 2 | `time__hours_to_friday_8utc` | 0.00590 | 0.0135 |
| 3 | `volume__obv` | 0.00565 | 0.0632 |
| 4 | `multi_timeframe__4h_atr_pct` | 0.00396 | 0.4098 |
| 5 | `swing_position__swing_pos_120` | 0.00388 | 0.0203 |
| 6 | `multi_timeframe__1d_trend` | 0.00371 | 0.2195 |
| 7 | `macd_extended__signal_zscore_50` | 0.00358 | 0.0227 |
| 8 | `volume__cmf_50` | 0.00322 | 0.0173 |
| 9 | `regime__trend_strength_20` | 0.00279 | 0.0150 |
| 10 | `momentum__stoch_d_9` | 0.00268 | 0.0118 |
| 11 | `volatility__realized_vol_10` | 0.00146 | 0.0190 |
| 12 | `ichimoku__senkou_a_vs_b` | 0.00115 | 0.0114 |
| 13 | `regime__choppiness_14` | 0.00087 | 0.0232 |
| 14 | `returns__zscore_100` | 0.00086 | 0.0103 |
| 15 | `time__hour_sin` | 0.00084 | 0.0105 |
| 16 | `sequence_patterns__outside_bar_density_10` | 0.00041 | 0.0105 |
| 17 | `regime__trend_strength_100` | 0.00031 | 0.0320 |
| 18 | `multi_timeframe__1d_atr_pct` | 0.00022 | 0.2209 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_100` | 9.19 ⚠️ |
| `swing_position__swing_pos_120` | 6.85 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.48 ⚠️ |
| `macd_extended__signal_zscore_50` | 4.14 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.77 ✅ |
| `regime__trend_strength_20` | 3.76 ✅ |
| `regime__trend_strength_100` | 3.45 ✅ |
| `multi_timeframe__1d_trend` | 2.97 ✅ |
| `ichimoku__senkou_a_vs_b` | 2.06 ✅ |
| `volume__cmf_50` | 1.66 ✅ |
| `momentum__stoch_d_9` | 1.66 ✅ |
| `volatility__realized_vol_10` | 1.65 ✅ |
| `regime__ret_kurt_50` | 1.25 ✅ |
| `regime__choppiness_14` | 1.17 ✅ |
| `volume__obv` | 1.14 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.06 ✅ |
| `time__hours_to_friday_8utc` | 1.03 ✅ |
| `time__hour_sin` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.00711, top_mi=0.4098, max_vif=9.19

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

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volume_obv](plots/joint_volume_obv.png)
