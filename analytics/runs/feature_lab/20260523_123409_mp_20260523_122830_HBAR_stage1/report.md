# Feature Lab: mp_20260523_122830_HBAR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **224**
- After correlation prune: **188**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_30` | 0.01539 | 0.0472 |
| 2 | `ichimoku__tk_spread` | 0.01210 | 0.0217 |
| 3 | `time__dom_cos` | 0.01119 | 0.0205 |
| 4 | `macd_extended__signal_zscore_50` | 0.00681 | 0.0140 |
| 5 | `regime__ret_skew_50` | 0.00636 | 0.0356 |
| 6 | `trend__adx_14` | 0.00633 | 0.0158 |
| 7 | `time__dom_sin` | 0.00602 | 0.0335 |
| 8 | `microstructure__cvd_change_50` | 0.00538 | 0.0184 |
| 9 | `multi_timeframe__4h_adx` | 0.00528 | 0.4200 |
| 10 | `multi_timeframe__4h_ema_dist_20` | 0.00423 | 0.4123 |
| 11 | `regime__vol_regime` | 0.00315 | 0.0145 |
| 12 | `sequence_patterns__inside_bar_density_20` | 0.00307 | 0.0111 |
| 13 | `multi_timeframe__1d_trend` | 0.00162 | 0.1953 |
| 14 | `swing_position__dist_to_high_120` | 0.00154 | 0.0175 |
| 15 | `multi_timeframe__4h_ema_cross` | 0.00044 | 0.0228 |
| 16 | `multi_timeframe__1d_ema_dist_20` | 0.00036 | 0.1964 |
| 17 | `momentum__cci_14` | 0.00022 | 0.0144 |
| 18 | `momentum__cci_28` | 0.00021 | 0.0196 |
| 19 | `sequence_patterns__same_dir_count_5` | 0.00021 | 0.0102 |
| 20 | `time__hour_cos` | 0.00007 | 0.0249 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 6.91 ⚠️ |
| `multi_timeframe__4h_ema_dist_20` | 5.51 ⚠️ |
| `macd_extended__signal_zscore_50` | 3.69 ✅ |
| `multi_timeframe__1d_trend` | 3.32 ✅ |
| `swing_position__dist_to_high_120` | 2.59 ✅ |
| `multi_timeframe__4h_ema_cross` | 2.22 ✅ |
| `momentum__cci_28` | 2.21 ✅ |
| `ichimoku__tk_spread` | 2.03 ✅ |
| `microstructure__cvd_change_50` | 1.89 ✅ |
| `momentum__cci_14` | 1.81 ✅ |
| `volatility__realized_vol_30` | 1.64 ✅ |
| `trend__adx_14` | 1.49 ✅ |
| `regime__vol_regime` | 1.45 ✅ |
| `multi_timeframe__4h_adx` | 1.40 ✅ |
| `regime__ret_skew_50` | 1.29 ✅ |
| `time__dom_cos` | 1.14 ✅ |
| `time__dom_sin` | 1.03 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.03 ✅ |
| `time__hour_cos` | 1.03 ✅ |
| `sequence_patterns__same_dir_count_5` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01539, top_mi=0.4200, max_vif=6.91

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

![joint_ichimoku_tk_spread](plots/joint_ichimoku_tk_spread.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
