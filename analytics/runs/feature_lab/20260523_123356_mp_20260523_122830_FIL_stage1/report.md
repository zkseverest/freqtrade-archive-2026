# Feature Lab: mp_20260523_122830_FIL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **195**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.01520 | 0.0426 |
| 2 | `multi_timeframe__1d_trend` | 0.01052 | 0.2032 |
| 3 | `trend__adx_14` | 0.00959 | 0.0253 |
| 4 | `volume__obv` | 0.00923 | 0.1024 |
| 5 | `trend__ema_spread_50_200` | 0.00834 | 0.0441 |
| 6 | `regime__vol_regime` | 0.00767 | 0.0241 |
| 7 | `ichimoku__cloud_thickness` | 0.00705 | 0.0134 |
| 8 | `volume__obv_change_50` | 0.00690 | 0.0129 |
| 9 | `trend__adx_28` | 0.00647 | 0.0326 |
| 10 | `regime__trend_strength_50` | 0.00563 | 0.0167 |
| 11 | `swing_position__swing_pos_120` | 0.00450 | 0.0311 |
| 12 | `multi_timeframe__4h_adx` | 0.00447 | 0.4583 |
| 13 | `swing_position__swing_pos_48` | 0.00426 | 0.0322 |
| 14 | `momentum__willr_14` | 0.00251 | 0.0172 |
| 15 | `regime__ret_kurt_50` | 0.00125 | 0.0454 |
| 16 | `multi_timeframe__4h_atr_pct` | 0.00112 | 0.4437 |
| 17 | `regime__choppiness_14` | 0.00099 | 0.0206 |
| 18 | `time__hour_cos` | 0.00055 | 0.0236 |
| 19 | `sequence_patterns__same_dir_count_8` | 0.00046 | 0.0173 |
| 20 | `time__is_us` | 0.00042 | 0.0171 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__adx_28` | 6.11 ⚠️ |
| `swing_position__swing_pos_48` | 4.64 ✅ |
| `swing_position__swing_pos_120` | 4.44 ✅ |
| `trend__ema_spread_50_200` | 4.08 ✅ |
| `trend__adx_14` | 3.85 ✅ |
| `regime__trend_strength_50` | 3.79 ✅ |
| `multi_timeframe__4h_adx` | 2.52 ✅ |
| `volume__obv_change_50` | 2.40 ✅ |
| `momentum__willr_14` | 2.06 ✅ |
| `multi_timeframe__1d_trend` | 1.92 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.39 ✅ |
| `regime__vol_regime` | 1.33 ✅ |
| `regime__choppiness_14` | 1.28 ✅ |
| `ichimoku__cloud_thickness` | 1.28 ✅ |
| `regime__ret_skew_50` | 1.26 ✅ |
| `volume__obv` | 1.21 ✅ |
| `regime__ret_kurt_50` | 1.14 ✅ |
| `time__hour_cos` | 1.09 ✅ |
| `time__is_us` | 1.06 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01520, top_mi=0.4583, max_vif=6.11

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_trend_adx_14](plots/joint_trend_adx_14.png)
