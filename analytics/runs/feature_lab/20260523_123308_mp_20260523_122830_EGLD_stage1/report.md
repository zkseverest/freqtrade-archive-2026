# Feature Lab: mp_20260523_122830_EGLD_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **191**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.02699 | 0.4098 |
| 2 | `volume__obv` | 0.00506 | 0.0583 |
| 3 | `volume__eom_14` | 0.00380 | 0.0124 |
| 4 | `volume__obv_change_50` | 0.00290 | 0.0105 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00275 | 0.0182 |
| 6 | `trend__adx_28` | 0.00268 | 0.0210 |
| 7 | `volatility__realized_vol_60` | 0.00210 | 0.0662 |
| 8 | `returns__autocorr_1_50` | 0.00204 | 0.0201 |
| 9 | `macd_extended__signal_zscore_50` | 0.00159 | 0.0120 |
| 10 | `regime__vol_regime` | 0.00143 | 0.0154 |
| 11 | `sequence_patterns__range_expansion_10_50` | 0.00124 | 0.0126 |
| 12 | `regime__trend_strength_100` | 0.00109 | 0.0172 |
| 13 | `returns__logret_lag_5` | 0.00086 | 0.0153 |
| 14 | `sequence_patterns__dir_signature_4` | 0.00074 | 0.0130 |
| 15 | `returns__logret_lag_13` | 0.00059 | 0.0192 |
| 16 | `time__hour_cos` | 0.00039 | 0.0118 |
| 17 | `sequence_patterns__is_outside_bar` | 0.00034 | 0.0156 |
| 18 | `multi_timeframe__4h_price_vs_ema200` | 0.00025 | 0.4061 |
| 19 | `returns__logret_lag_3` | 0.00009 | 0.0155 |
| 20 | `microstructure__gap_open` | 0.00006 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 4.75 ✅ |
| `volatility__realized_vol_60` | 3.83 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.24 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.15 ✅ |
| `regime__vol_regime` | 2.84 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.74 ✅ |
| `regime__trend_strength_100` | 2.47 ✅ |
| `macd_extended__signal_zscore_50` | 1.68 ✅ |
| `trend__adx_28` | 1.55 ✅ |
| `sequence_patterns__dir_signature_4` | 1.51 ✅ |
| `returns__logret_lag_3` | 1.48 ✅ |
| `volume__eom_14` | 1.32 ✅ |
| `volume__obv_change_50` | 1.23 ✅ |
| `volume__obv` | 1.17 ✅ |
| `returns__logret_lag_13` | 1.07 ✅ |
| `returns__logret_lag_5` | 1.06 ✅ |
| `returns__autocorr_1_50` | 1.05 ✅ |
| `time__hour_cos` | 1.03 ✅ |
| `microstructure__gap_open` | 1.00 ✅ |
| `sequence_patterns__is_outside_bar` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02699, top_mi=0.4098, max_vif=4.75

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

![joint_volume_eom_14](plots/joint_volume_eom_14.png)

![joint_volume_obv](plots/joint_volume_obv.png)
