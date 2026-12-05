# Feature Lab: mp_20260523_122830_SUI_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **171**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__cmf_50` | 0.03983 | 0.1348 |
| 2 | `volume__vol_zscore_100` | 0.02243 | 0.0934 |
| 3 | `momentum__cci_21` | 0.01938 | 0.0375 |
| 4 | `macd_extended__price_macd_corr_20` | 0.01865 | 0.0182 |
| 5 | `ichimoku__chikou_dist` | 0.01802 | 0.0525 |
| 6 | `time__hours_to_friday_8utc` | 0.01573 | 0.0534 |
| 7 | `multi_timeframe__1d_trend` | 0.01226 | 0.0358 |
| 8 | `volatility__atr_7` | 0.01018 | 0.0293 |
| 9 | `momentum__stoch_d_14` | 0.01004 | 0.0512 |
| 10 | `swing_position__dist_to_high_120` | 0.00911 | 0.0600 |
| 11 | `time__dow_cos` | 0.00887 | 0.0194 |
| 12 | `swing_position__swing_pos_8` | 0.00777 | 0.0445 |
| 13 | `time__dom_sin` | 0.00773 | 0.0534 |
| 14 | `swing_position__dist_to_high_8` | 0.00731 | 0.0275 |
| 15 | `multi_timeframe__1d_atr_pct` | 0.00677 | 0.0484 |
| 16 | `ichimoku__tk_spread` | 0.00521 | 0.0320 |
| 17 | `microstructure__close_position` | 0.00341 | 0.0504 |
| 18 | `trend__ema_dist_10` | 0.00338 | 0.0425 |
| 19 | `trend__ema_spread_50_200` | 0.00307 | 0.0570 |
| 20 | `volume__obv_change_50` | 0.00191 | 0.0343 |
| 21 | `returns__autocorr_1_50` | 0.00183 | 0.0318 |
| 22 | `macd_extended__divergence_5` | 0.00153 | 0.0258 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__tk_spread` | 7.19 ⚠️ |
| `ichimoku__chikou_dist` | 7.07 ⚠️ |
| `trend__ema_dist_10` | 4.44 ✅ |
| `momentum__stoch_d_14` | 4.36 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.22 ✅ |
| `trend__ema_spread_50_200` | 4.22 ✅ |
| `swing_position__swing_pos_8` | 3.72 ✅ |
| `swing_position__dist_to_high_8` | 3.67 ✅ |
| `swing_position__dist_to_high_120` | 2.87 ✅ |
| `multi_timeframe__1d_trend` | 2.77 ✅ |
| `volatility__atr_7` | 2.60 ✅ |
| `momentum__cci_21` | 2.16 ✅ |
| `volume__vol_zscore_100` | 2.12 ✅ |
| `volume__obv_change_50` | 1.97 ✅ |
| `volume__cmf_50` | 1.89 ✅ |
| `macd_extended__price_macd_corr_20` | 1.46 ✅ |
| `microstructure__close_position` | 1.38 ✅ |
| `returns__autocorr_1_50` | 1.26 ✅ |
| `macd_extended__divergence_5` | 1.24 ✅ |
| `time__hours_to_friday_8utc` | 1.17 ✅ |
| `time__dow_cos` | 1.12 ✅ |
| `time__dom_sin` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03983, top_mi=0.1348, max_vif=7.19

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

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)

![joint_volume_vol_zscore_100](plots/joint_volume_vol_zscore_100.png)
