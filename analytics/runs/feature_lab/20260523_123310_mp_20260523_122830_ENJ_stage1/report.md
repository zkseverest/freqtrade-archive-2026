# Feature Lab: mp_20260523_122830_ENJ_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **223**
- After correlation prune: **188**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__adx_28` | 0.02091 | 0.0296 |
| 2 | `microstructure__cvd_change_50` | 0.01197 | 0.0197 |
| 3 | `regime__ret_kurt_50` | 0.01046 | 0.0295 |
| 4 | `swing_position__dist_to_high_240` | 0.00761 | 0.0152 |
| 5 | `regime__trend_strength_100` | 0.00557 | 0.0392 |
| 6 | `regime__trend_strength_50` | 0.00398 | 0.0233 |
| 7 | `multi_timeframe__4h_adx` | 0.00394 | 0.4135 |
| 8 | `swing_position__dist_to_high_120` | 0.00386 | 0.0139 |
| 9 | `volume__obv` | 0.00304 | 0.0621 |
| 10 | `time__is_us` | 0.00239 | 0.0158 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00176 | 0.2057 |
| 12 | `returns__autocorr_1_50` | 0.00102 | 0.0161 |
| 13 | `multi_timeframe__1d_ema_dist_20` | 0.00092 | 0.1997 |
| 14 | `regime__trend_strength_20` | 0.00075 | 0.0127 |
| 15 | `sequence_patterns__is_outside_bar` | 0.00008 | 0.0162 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 5.46 ⚠️ |
| `regime__trend_strength_100` | 5.38 ⚠️ |
| `regime__trend_strength_50` | 4.25 ✅ |
| `swing_position__dist_to_high_120` | 2.71 ✅ |
| `swing_position__dist_to_high_240` | 2.68 ✅ |
| `trend__adx_28` | 2.25 ✅ |
| `multi_timeframe__4h_adx` | 2.21 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.08 ✅ |
| `regime__trend_strength_20` | 2.00 ✅ |
| `microstructure__cvd_change_50` | 1.98 ✅ |
| `volume__obv` | 1.78 ✅ |
| `regime__ret_kurt_50` | 1.17 ✅ |
| `returns__autocorr_1_50` | 1.11 ✅ |
| `sequence_patterns__is_outside_bar` | 1.00 ✅ |
| `time__is_us` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.02091, top_mi=0.4135, max_vif=5.46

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

![joint_microstructure_cvd_change_50](plots/joint_microstructure_cvd_change_50.png)

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)
