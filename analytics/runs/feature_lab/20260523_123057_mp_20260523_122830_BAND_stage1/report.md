# Feature Lab: mp_20260523_122830_BAND_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **190**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_cos` | 0.01873 | 0.0216 |
| 2 | `multi_timeframe__1d_trend` | 0.01532 | 0.1986 |
| 3 | `regime__trend_strength_50` | 0.01019 | 0.0208 |
| 4 | `volume__obv` | 0.00625 | 0.0471 |
| 5 | `regime__choppiness_28` | 0.00553 | 0.0154 |
| 6 | `regime__ret_kurt_50` | 0.00530 | 0.0259 |
| 7 | `macd_extended__macd_zscore_50` | 0.00512 | 0.0188 |
| 8 | `regime__vol_regime` | 0.00511 | 0.0223 |
| 9 | `swing_position__swing_pos_48` | 0.00210 | 0.0135 |
| 10 | `swing_position__swing_pos_120` | 0.00198 | 0.0173 |
| 11 | `macd_extended__price_macd_corr_20` | 0.00168 | 0.0186 |
| 12 | `ichimoku__tk_spread` | 0.00110 | 0.0124 |
| 13 | `multi_timeframe__4h_atr_pct` | 0.00089 | 0.3900 |
| 14 | `time__hour_sin` | 0.00085 | 0.0129 |
| 15 | `multi_timeframe__4h_trend` | 0.00045 | 0.3971 |
| 16 | `regime__ret_skew_50` | 0.00043 | 0.0255 |
| 17 | `ichimoku__price_vs_cloud` | 0.00014 | 0.0194 |
| 18 | `sequence_patterns__same_dir_count_8` | 0.00008 | 0.0130 |
| 19 | `sequence_patterns__ll_count_5` | 0.00007 | 0.0158 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_trend` | 8.48 ⚠️ |
| `regime__trend_strength_50` | 7.81 ⚠️ |
| `swing_position__swing_pos_48` | 7.24 ⚠️ |
| `macd_extended__macd_zscore_50` | 4.92 ✅ |
| `ichimoku__price_vs_cloud` | 4.68 ✅ |
| `swing_position__swing_pos_120` | 4.53 ✅ |
| `multi_timeframe__1d_trend` | 2.65 ✅ |
| `ichimoku__tk_spread` | 2.37 ✅ |
| `volume__obv` | 1.84 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.44 ✅ |
| `regime__ret_skew_50` | 1.42 ✅ |
| `sequence_patterns__ll_count_5` | 1.40 ✅ |
| `regime__choppiness_28` | 1.23 ✅ |
| `regime__ret_kurt_50` | 1.18 ✅ |
| `macd_extended__price_macd_corr_20` | 1.16 ✅ |
| `regime__vol_regime` | 1.09 ✅ |
| `time__dom_cos` | 1.07 ✅ |
| `time__hour_sin` | 1.03 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01873, top_mi=0.3971, max_vif=8.48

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

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_regime_trend_strength_50](plots/joint_regime_trend_strength_50.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)
