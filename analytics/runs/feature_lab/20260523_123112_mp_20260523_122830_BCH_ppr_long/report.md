# Feature Lab: mp_20260523_122830_BCH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__stoch_d_9` | 0.02487 | 0.0446 |
| 2 | `volume__obv_change_50` | 0.01975 | 0.0256 |
| 3 | `ichimoku__cloud_thickness` | 0.01828 | 0.0341 |
| 4 | `volume__vol_ratio_50` | 0.01406 | 0.0227 |
| 5 | `trend__adx_14` | 0.00896 | 0.0140 |
| 6 | `microstructure__open_position` | 0.00827 | 0.0518 |
| 7 | `returns__autocorr_1_20` | 0.00715 | 0.0229 |
| 8 | `macd_extended__bars_since_macd_zero_cross` | 0.00678 | 0.0671 |
| 9 | `macd_extended__hist_energy_20` | 0.00665 | 0.0826 |
| 10 | `sequence_patterns__same_dir_count_5` | 0.00623 | 0.0169 |
| 11 | `sequence_patterns__dir_signature_4` | 0.00588 | 0.0391 |
| 12 | `momentum__rsi_14` | 0.00547 | 0.0160 |
| 13 | `sequence_patterns__same_dir_count_3` | 0.00314 | 0.0206 |
| 14 | `multi_timeframe__4h_ema_cross` | 0.00207 | 0.0167 |
| 15 | `multi_timeframe__4h_rsi_14` | 0.00126 | 0.0435 |
| 16 | `sequence_patterns__is_wr4` | 0.00068 | 0.0503 |
| 17 | `regime__hurst_50` | 0.00061 | 0.0560 |
| 18 | `time__is_us` | 0.00032 | 0.0678 |
| 19 | `sequence_patterns__is_wr7` | 0.00028 | 0.0554 |
| 20 | `multi_timeframe__1d_trend` | 0.00002 | 0.0367 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_14` | 7.36 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 5.19 ⚠️ |
| `sequence_patterns__same_dir_count_5` | 3.63 ✅ |
| `momentum__stoch_d_9` | 3.25 ✅ |
| `sequence_patterns__dir_signature_4` | 2.72 ✅ |
| `multi_timeframe__4h_ema_cross` | 2.21 ✅ |
| `sequence_patterns__is_wr7` | 1.95 ✅ |
| `sequence_patterns__is_wr4` | 1.83 ✅ |
| `macd_extended__hist_energy_20` | 1.74 ✅ |
| `volume__vol_ratio_50` | 1.57 ✅ |
| `multi_timeframe__1d_trend` | 1.56 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.55 ✅ |
| `regime__hurst_50` | 1.54 ✅ |
| `trend__adx_14` | 1.44 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.39 ✅ |
| `microstructure__open_position` | 1.26 ✅ |
| `ichimoku__cloud_thickness` | 1.21 ✅ |
| `volume__obv_change_50` | 1.13 ✅ |
| `returns__autocorr_1_20` | 1.12 ✅ |
| `time__is_us` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02487, top_mi=0.0826, max_vif=7.36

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_momentum_stoch_d_9](plots/joint_momentum_stoch_d_9.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
