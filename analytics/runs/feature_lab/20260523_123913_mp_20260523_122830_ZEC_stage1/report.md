# Feature Lab: mp_20260523_122830_ZEC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **188**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_60` | 0.01725 | 0.0739 |
| 2 | `multi_timeframe__1d_trend` | 0.01586 | 0.2067 |
| 3 | `microstructure__cvd_change_50` | 0.00560 | 0.0189 |
| 4 | `volatility__atr_ratio_200` | 0.00492 | 0.0151 |
| 5 | `regime__choppiness_28` | 0.00477 | 0.0092 |
| 6 | `trend__ema_spread_50_200` | 0.00464 | 0.0236 |
| 7 | `sequence_patterns__hl_count_20` | 0.00454 | 0.0121 |
| 8 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00432 | 0.0109 |
| 9 | `volume__mfi_14` | 0.00383 | 0.0107 |
| 10 | `volume__obv_change_50` | 0.00352 | 0.0265 |
| 11 | `multi_timeframe__4h_ema_dist_20` | 0.00182 | 0.4052 |
| 12 | `volume__mfi_28` | 0.00180 | 0.0091 |
| 13 | `volatility__bb_width_50` | 0.00078 | 0.0162 |
| 14 | `regime__vol_regime` | 0.00067 | 0.0110 |
| 15 | `time__dom_sin` | 0.00013 | 0.0115 |
| 16 | `microstructure__gap_open` | 0.00010 | 0.0151 |
| 17 | `swing_position__swing_pos_48` | 0.00009 | 0.0148 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 8.10 ⚠️ |
| `volatility__realized_vol_60` | 5.86 ⚠️ |
| `multi_timeframe__4h_ema_dist_20` | 5.18 ⚠️ |
| `multi_timeframe__1d_trend` | 4.85 ✅ |
| `trend__ema_spread_50_200` | 4.64 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 4.33 ✅ |
| `volatility__bb_width_50` | 3.43 ✅ |
| `volume__mfi_28` | 3.38 ✅ |
| `swing_position__swing_pos_48` | 3.31 ✅ |
| `volume__mfi_14` | 2.38 ✅ |
| `sequence_patterns__hl_count_20` | 2.01 ✅ |
| `microstructure__cvd_change_50` | 1.99 ✅ |
| `regime__vol_regime` | 1.59 ✅ |
| `regime__choppiness_28` | 1.33 ✅ |
| `time__dom_sin` | 1.08 ✅ |
| `volume__obv_change_50` | 1.03 ✅ |
| `microstructure__gap_open` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.01725, top_mi=0.4052, max_vif=8.10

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

![joint_microstructure_cvd_change_50](plots/joint_microstructure_cvd_change_50.png)

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
