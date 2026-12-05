# Feature Lab: mp_20260523_122830_SOL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **170**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_cos` | 0.02069 | 0.0979 |
| 2 | `volume__obv_change_50` | 0.01752 | 0.0411 |
| 3 | `macd_extended__hist_energy_20` | 0.01249 | 0.0454 |
| 4 | `multi_timeframe__4h_atr_pct` | 0.01081 | 0.0199 |
| 5 | `trend__dmn_28` | 0.01008 | 0.0357 |
| 6 | `microstructure__true_range_rel` | 0.00855 | 0.0519 |
| 7 | `time__dom_sin` | 0.00846 | 0.0582 |
| 8 | `microstructure__body_ratio` | 0.00766 | 0.0892 |
| 9 | `sequence_patterns__close_pos_in_3_range` | 0.00312 | 0.0226 |
| 10 | `volume__obv_change_10` | 0.00264 | 0.1070 |
| 11 | `momentum__rsi_7` | 0.00224 | 0.0315 |
| 12 | `sequence_patterns__is_wr7` | 0.00081 | 0.0212 |
| 13 | `time__dow_cos` | 0.00073 | 0.1435 |
| 14 | `swing_position__swing_pos_48` | 0.00061 | 0.0190 |
| 15 | `regime__is_strong_trend` | 0.00049 | 0.0597 |
| 16 | `volume__vol_zscore_100` | 0.00029 | 0.0185 |
| 17 | `time__is_europe` | 0.00028 | 0.0793 |
| 18 | `multi_timeframe__4h_adx` | 0.00012 | 0.0447 |
| 19 | `multi_timeframe__4h_ema_cross` | 0.00004 | 0.0210 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__true_range_rel` | 5.37 ⚠️ |
| `volume__vol_zscore_100` | 4.32 ✅ |
| `swing_position__swing_pos_48` | 3.56 ✅ |
| `trend__dmn_28` | 3.47 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.36 ✅ |
| `momentum__rsi_7` | 3.28 ✅ |
| `macd_extended__hist_energy_20` | 2.34 ✅ |
| `sequence_patterns__is_wr7` | 1.55 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.46 ✅ |
| `multi_timeframe__4h_adx` | 1.45 ✅ |
| `microstructure__body_ratio` | 1.33 ✅ |
| `multi_timeframe__4h_ema_cross` | 1.26 ✅ |
| `volume__obv_change_10` | 1.20 ✅ |
| `regime__is_strong_trend` | 1.17 ✅ |
| `time__is_europe` | 1.09 ✅ |
| `time__dom_cos` | 1.08 ✅ |
| `time__dow_cos` | 1.04 ✅ |
| `time__dom_sin` | 1.04 ✅ |
| `volume__obv_change_50` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02069, top_mi=0.1435, max_vif=5.37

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

![joint_macd_extended_hist_energy_20](plots/joint_macd_extended_hist_energy_20.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
