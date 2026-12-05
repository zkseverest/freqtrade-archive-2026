# Feature Lab: mp_20260523_122830_1000SHIB_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **214**
- After correlation prune: **168**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_10` | 0.02890 | 0.0464 |
| 2 | `regime__vol_regime` | 0.02678 | 0.0749 |
| 3 | `returns__cum_ret_5` | 0.02320 | 0.0411 |
| 4 | `microstructure__close_position` | 0.02020 | 0.0529 |
| 5 | `volume__obv_change_10` | 0.01895 | 0.0206 |
| 6 | `swing_position__dist_to_low_8` | 0.01608 | 0.0802 |
| 7 | `volatility__atr_7` | 0.01244 | 0.0538 |
| 8 | `time__hour_sin` | 0.01047 | 0.0326 |
| 9 | `volatility__bb_width_20` | 0.00986 | 0.0371 |
| 10 | `momentum__willr_14` | 0.00923 | 0.0771 |
| 11 | `sequence_patterns__trend_structure_5` | 0.00824 | 0.0654 |
| 12 | `momentum__stoch_d_21` | 0.00745 | 0.0314 |
| 13 | `microstructure__cvd_change_20` | 0.00740 | 0.0622 |
| 14 | `trend__ema_spread_50_200` | 0.00642 | 0.0270 |
| 15 | `macd_extended__price_macd_corr_20` | 0.00541 | 0.0510 |
| 16 | `multi_timeframe__1d_trend` | 0.00506 | 0.0626 |
| 17 | `momentum__rsi_50` | 0.00402 | 0.0367 |
| 18 | `macd_extended__bars_since_macd_zero_cross` | 0.00389 | 0.0277 |
| 19 | `sequence_patterns__trend_structure_10` | 0.00361 | 0.0266 |
| 20 | `multi_timeframe__1d_atr_pct` | 0.00350 | 0.1002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__roc_10` | 7.83 ⚠️ |
| `momentum__willr_14` | 7.46 ⚠️ |
| `momentum__rsi_50` | 6.80 ⚠️ |
| `momentum__stoch_d_21` | 6.59 ⚠️ |
| `trend__ema_spread_50_200` | 5.23 ⚠️ |
| `sequence_patterns__trend_structure_10` | 5.17 ⚠️ |
| `volatility__atr_7` | 3.97 ✅ |
| `swing_position__dist_to_low_8` | 3.92 ✅ |
| `volume__obv_change_10` | 3.73 ✅ |
| `volatility__bb_width_20` | 3.45 ✅ |
| `microstructure__cvd_change_20` | 3.26 ✅ |
| `sequence_patterns__trend_structure_5` | 3.15 ✅ |
| `returns__cum_ret_5` | 3.12 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.11 ✅ |
| `regime__vol_regime` | 2.37 ✅ |
| `multi_timeframe__1d_trend` | 2.36 ✅ |
| `macd_extended__price_macd_corr_20` | 1.62 ✅ |
| `microstructure__close_position` | 1.26 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.25 ✅ |
| `time__hour_sin` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02890, top_mi=0.1002, max_vif=7.83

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

![joint_momentum_roc_10](plots/joint_momentum_roc_10.png)

![joint_regime_vol_regime](plots/joint_regime_vol_regime.png)

![joint_returns_cum_ret_5](plots/joint_returns_cum_ret_5.png)
