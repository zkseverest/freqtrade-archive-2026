# Feature Lab: mp_20260523_122830_SUSHI_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **190**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_cos` | 0.01841 | 0.0114 |
| 2 | `volume__obv` | 0.00584 | 0.0561 |
| 3 | `volatility__bb_width_20` | 0.00576 | 0.0119 |
| 4 | `regime__vol_regime` | 0.00521 | 0.0166 |
| 5 | `macd_extended__signal_zscore_50` | 0.00484 | 0.0370 |
| 6 | `momentum__cci_21` | 0.00218 | 0.0122 |
| 7 | `regime__hurst_50` | 0.00213 | 0.0127 |
| 8 | `volatility__realized_vol_60` | 0.00181 | 0.0677 |
| 9 | `multi_timeframe__1d_atr_pct` | 0.00177 | 0.2062 |
| 10 | `sequence_patterns__inside_bar_density_10` | 0.00161 | 0.0145 |
| 11 | `ichimoku__senkou_a_vs_b` | 0.00139 | 0.0200 |
| 12 | `multi_timeframe__1d_ema_dist_20` | 0.00090 | 0.2056 |
| 13 | `trend__ema_dist_100` | 0.00073 | 0.0192 |
| 14 | `multi_timeframe__4h_adx` | 0.00073 | 0.3991 |
| 15 | `trend__adx_28` | 0.00067 | 0.0163 |
| 16 | `returns__cum_ret_50` | 0.00033 | 0.0276 |
| 17 | `multi_timeframe__4h_price_vs_ema200` | 0.00013 | 0.4072 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_price_vs_ema200` | 9.32 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 8.91 ⚠️ |
| `trend__ema_dist_100` | 6.94 ⚠️ |
| `returns__cum_ret_50` | 4.91 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.67 ✅ |
| `volatility__bb_width_20` | 2.76 ✅ |
| `macd_extended__signal_zscore_50` | 2.54 ✅ |
| `volatility__realized_vol_60` | 2.41 ✅ |
| `momentum__cci_21` | 1.87 ✅ |
| `trend__adx_28` | 1.73 ✅ |
| `multi_timeframe__4h_adx` | 1.72 ✅ |
| `regime__vol_regime` | 1.33 ✅ |
| `volume__obv` | 1.32 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.25 ✅ |
| `regime__hurst_50` | 1.16 ✅ |
| `time__dom_cos` | 1.15 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.01841, top_mi=0.4072, max_vif=9.32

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

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)

![joint_volume_obv](plots/joint_volume_obv.png)
