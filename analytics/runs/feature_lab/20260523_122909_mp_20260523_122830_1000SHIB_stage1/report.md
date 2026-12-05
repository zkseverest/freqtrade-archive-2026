# Feature Lab: mp_20260523_122830_1000SHIB_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **185**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.03539 | 0.4089 |
| 2 | `time__dom_cos` | 0.00884 | 0.0137 |
| 3 | `volume__mfi_14` | 0.00427 | 0.0106 |
| 4 | `returns__autocorr_1_50` | 0.00254 | 0.0171 |
| 5 | `volume__obv_change_50` | 0.00238 | 0.0098 |
| 6 | `regime__vol_regime` | 0.00228 | 0.0172 |
| 7 | `regime__ret_skew_50` | 0.00221 | 0.0337 |
| 8 | `multi_timeframe__4h_ema_dist_20` | 0.00198 | 0.4158 |
| 9 | `sequence_patterns__trend_structure_10` | 0.00194 | 0.0117 |
| 10 | `sequence_patterns__hl_count_10` | 0.00186 | 0.0198 |
| 11 | `multi_timeframe__1d_ema_dist_20` | 0.00184 | 0.2132 |
| 12 | `volume__obv` | 0.00174 | 0.0722 |
| 13 | `trend__adx_28` | 0.00153 | 0.0184 |
| 14 | `volatility__gk_vol_30` | 0.00130 | 0.0385 |
| 15 | `momentum__cci_21` | 0.00128 | 0.0101 |
| 16 | `sequence_patterns__range_expansion_10_50` | 0.00090 | 0.0101 |
| 17 | `trend__macd` | 0.00026 | 0.0103 |
| 18 | `time__is_weekend` | 0.00016 | 0.0098 |
| 19 | `time__dow_sin` | 0.00010 | 0.0108 |
| 20 | `returns__logret_lag_3` | 0.00005 | 0.0127 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__trend_structure_10` | 6.79 ⚠️ |
| `sequence_patterns__hl_count_10` | 5.80 ⚠️ |
| `regime__vol_regime` | 3.01 ✅ |
| `time__is_weekend` | 2.92 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.86 ✅ |
| `time__dow_sin` | 2.75 ✅ |
| `trend__macd` | 2.00 ✅ |
| `volume__mfi_14` | 1.91 ✅ |
| `multi_timeframe__4h_ema_dist_20` | 1.80 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.68 ✅ |
| `volatility__gk_vol_30` | 1.48 ✅ |
| `momentum__cci_21` | 1.36 ✅ |
| `volume__obv` | 1.31 ✅ |
| `trend__adx_28` | 1.21 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 1.17 ✅ |
| `returns__autocorr_1_50` | 1.10 ✅ |
| `regime__ret_skew_50` | 1.09 ✅ |
| `returns__logret_lag_3` | 1.07 ✅ |
| `time__dom_cos` | 1.05 ✅ |
| `volume__obv_change_50` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03539, top_mi=0.4158, max_vif=6.79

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

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
