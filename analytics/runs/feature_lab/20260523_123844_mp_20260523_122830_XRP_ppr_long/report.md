# Feature Lab: mp_20260523_122830_XRP_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_30` | 0.04108 | 0.0523 |
| 2 | `volume__cmf_20` | 0.01447 | 0.0514 |
| 3 | `multi_timeframe__4h_adx` | 0.01374 | 0.0395 |
| 4 | `volatility__realized_vol_10` | 0.01325 | 0.0564 |
| 5 | `returns__autocorr_1_20` | 0.00930 | 0.0758 |
| 6 | `time__is_sunday` | 0.00928 | 0.0174 |
| 7 | `volume__mfi_28` | 0.00699 | 0.0223 |
| 8 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00503 | 0.0587 |
| 9 | `returns__logret_lag_1` | 0.00455 | 0.0485 |
| 10 | `macd_extended__divergence_5` | 0.00407 | 0.0334 |
| 11 | `multi_timeframe__4h_price_vs_ema200` | 0.00397 | 0.0161 |
| 12 | `regime__trend_strength_50` | 0.00284 | 0.0324 |
| 13 | `volume__vol_ratio_50` | 0.00220 | 0.0688 |
| 14 | `trend__macd` | 0.00200 | 0.0205 |
| 15 | `swing_position__dist_to_low_12` | 0.00150 | 0.0259 |
| 16 | `multi_timeframe__1d_atr_pct` | 0.00136 | 0.0330 |
| 17 | `momentum__willr_28` | 0.00107 | 0.0561 |
| 18 | `sequence_patterns__is_nr7` | 0.00103 | 0.0296 |
| 19 | `trend__ema_spread_50_200` | 0.00085 | 0.0256 |
| 20 | `time__is_weekend` | 0.00081 | 0.1375 |
| 21 | `swing_position__dist_to_low_240` | 0.00029 | 0.0324 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_spread_50_200` | 7.48 ⚠️ |
| `trend__macd` | 7.12 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 6.61 ⚠️ |
| `volatility__realized_vol_10` | 6.58 ⚠️ |
| `regime__trend_strength_50` | 6.03 ⚠️ |
| `volatility__realized_vol_30` | 5.59 ⚠️ |
| `momentum__willr_28` | 4.33 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 4.30 ✅ |
| `volume__mfi_28` | 3.28 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.74 ✅ |
| `swing_position__dist_to_low_12` | 2.58 ✅ |
| `multi_timeframe__4h_adx` | 2.20 ✅ |
| `volume__vol_ratio_50` | 2.18 ✅ |
| `time__is_weekend` | 2.05 ✅ |
| `time__is_sunday` | 2.05 ✅ |
| `swing_position__dist_to_low_240` | 1.76 ✅ |
| `volume__cmf_20` | 1.57 ✅ |
| `returns__logret_lag_1` | 1.46 ✅ |
| `returns__autocorr_1_20` | 1.16 ✅ |
| `macd_extended__divergence_5` | 1.11 ✅ |
| `sequence_patterns__is_nr7` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.04108, top_mi=0.1375, max_vif=7.48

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

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
