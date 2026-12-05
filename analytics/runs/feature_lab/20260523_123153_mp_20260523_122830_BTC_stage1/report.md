# Feature Lab: mp_20260523_122830_BTC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **187**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dow_sin` | 0.00726 | 0.0267 |
| 2 | `volatility__bb_width_50` | 0.00629 | 0.0303 |
| 3 | `regime__vol_regime` | 0.00482 | 0.0323 |
| 4 | `volume__obv` | 0.00383 | 0.0447 |
| 5 | `multi_timeframe__4h_adx` | 0.00321 | 0.4235 |
| 6 | `regime__ret_skew_50` | 0.00296 | 0.0322 |
| 7 | `sequence_patterns__range_expansion_10_50` | 0.00277 | 0.0168 |
| 8 | `volume__obv_change_50` | 0.00250 | 0.0136 |
| 9 | `multi_timeframe__1d_atr_pct` | 0.00247 | 0.2094 |
| 10 | `time__hours_to_friday_8utc` | 0.00212 | 0.0534 |
| 11 | `returns__logret_lag_1` | 0.00194 | 0.0155 |
| 12 | `sequence_patterns__inside_bar_density_20` | 0.00171 | 0.0136 |
| 13 | `trend__adx_14` | 0.00130 | 0.0120 |
| 14 | `regime__hurst_50` | 0.00117 | 0.0198 |
| 15 | `sequence_patterns__range_expansion_5_20` | 0.00107 | 0.0105 |
| 16 | `sequence_patterns__outside_bar_density_20` | 0.00104 | 0.0118 |
| 17 | `volume__vol_zscore_100` | 0.00069 | 0.0226 |
| 18 | `regime__ret_kurt_50` | 0.00056 | 0.0394 |
| 19 | `trend__ema_spread_50_200` | 0.00044 | 0.0320 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__range_expansion_10_50` | 3.21 ✅ |
| `regime__vol_regime` | 2.96 ✅ |
| `volatility__bb_width_50` | 2.88 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.33 ✅ |
| `time__dow_sin` | 2.26 ✅ |
| `trend__adx_14` | 2.03 ✅ |
| `time__hours_to_friday_8utc` | 1.95 ✅ |
| `volume__obv` | 1.70 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.67 ✅ |
| `volume__vol_zscore_100` | 1.48 ✅ |
| `trend__ema_spread_50_200` | 1.47 ✅ |
| `multi_timeframe__4h_adx` | 1.25 ✅ |
| `regime__hurst_50` | 1.18 ✅ |
| `regime__ret_kurt_50` | 1.16 ✅ |
| `regime__ret_skew_50` | 1.12 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.09 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.05 ✅ |
| `returns__logret_lag_1` | 1.01 ✅ |
| `volume__obv_change_50` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.00726, top_mi=0.4235, max_vif=3.21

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

![joint_regime_vol_regime](plots/joint_regime_vol_regime.png)

![joint_time_dow_sin](plots/joint_time_dow_sin.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
