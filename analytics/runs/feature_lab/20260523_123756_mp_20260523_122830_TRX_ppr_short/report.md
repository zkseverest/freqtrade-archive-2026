# Feature Lab: mp_20260523_122830_TRX_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **216**
- After correlation prune: **167**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_sin` | 0.03637 | 0.1504 |
| 2 | `volume__cmf_50` | 0.02123 | 0.0254 |
| 3 | `volume__vol_zscore_100` | 0.01563 | 0.0389 |
| 4 | `swing_position__dist_to_high_120` | 0.00724 | 0.0678 |
| 5 | `sequence_patterns__dir_signature_8` | 0.00675 | 0.0466 |
| 6 | `macd_extended__price_macd_corr_10` | 0.00473 | 0.0351 |
| 7 | `swing_position__dist_to_high_48` | 0.00470 | 0.0319 |
| 8 | `volume__obv` | 0.00419 | 0.0855 |
| 9 | `sequence_patterns__inside_bar_density_10` | 0.00418 | 0.0334 |
| 10 | `multi_timeframe__1d_trend` | 0.00366 | 0.0229 |
| 11 | `swing_position__dist_to_high_24` | 0.00363 | 0.0255 |
| 12 | `returns__ret_lag_1` | 0.00289 | 0.0680 |
| 13 | `volatility__gk_vol_10` | 0.00289 | 0.0643 |
| 14 | `microstructure__open_position` | 0.00265 | 0.0634 |
| 15 | `swing_position__dist_to_high_240` | 0.00227 | 0.0140 |
| 16 | `volume__cmf_20` | 0.00155 | 0.0629 |
| 17 | `ichimoku__price_vs_kijun` | 0.00061 | 0.0215 |
| 18 | `time__is_overlap_eu_us` | 0.00016 | 0.0518 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_24` | 6.54 ⚠️ |
| `ichimoku__price_vs_kijun` | 4.98 ✅ |
| `swing_position__dist_to_high_48` | 4.80 ✅ |
| `volume__cmf_20` | 3.90 ✅ |
| `swing_position__dist_to_high_120` | 3.49 ✅ |
| `volume__cmf_50` | 2.87 ✅ |
| `swing_position__dist_to_high_240` | 2.85 ✅ |
| `volume__obv` | 2.22 ✅ |
| `multi_timeframe__1d_trend` | 2.14 ✅ |
| `volatility__gk_vol_10` | 1.45 ✅ |
| `returns__ret_lag_1` | 1.44 ✅ |
| `volume__vol_zscore_100` | 1.34 ✅ |
| `sequence_patterns__dir_signature_8` | 1.25 ✅ |
| `macd_extended__price_macd_corr_10` | 1.25 ✅ |
| `time__dom_sin` | 1.18 ✅ |
| `microstructure__open_position` | 1.16 ✅ |
| `time__is_overlap_eu_us` | 1.10 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.03637, top_mi=0.1504, max_vif=6.54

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

![joint_time_dom_sin](plots/joint_time_dom_sin.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)

![joint_volume_vol_zscore_100](plots/joint_volume_vol_zscore_100.png)
