# Feature Lab: mp_20260523_122830_HBAR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__tk_spread` | 0.04154 | 0.0402 |
| 2 | `microstructure__body_ratio` | 0.01456 | 0.0432 |
| 3 | `swing_position__dist_to_high_24` | 0.01076 | 0.0232 |
| 4 | `time__hours_to_friday_8utc` | 0.01012 | 0.0682 |
| 5 | `sequence_patterns__range_expansion_5_20` | 0.00955 | 0.0221 |
| 6 | `time__dow_sin` | 0.00896 | 0.0606 |
| 7 | `volume__cmf_50` | 0.00757 | 0.0484 |
| 8 | `ichimoku__price_to_cloud_bot` | 0.00713 | 0.0438 |
| 9 | `multi_timeframe__1d_ema_dist_20` | 0.00579 | 0.0550 |
| 10 | `time__dow_cos` | 0.00435 | 0.0291 |
| 11 | `swing_position__dist_to_high_8` | 0.00430 | 0.0460 |
| 12 | `sequence_patterns__outside_bar_density_20` | 0.00379 | 0.0217 |
| 13 | `regime__ret_kurt_50` | 0.00372 | 0.0310 |
| 14 | `sequence_patterns__outside_bar_density_10` | 0.00129 | 0.0286 |
| 15 | `swing_position__swing_pos_240` | 0.00078 | 0.0399 |
| 16 | `macd_extended__hist_energy_20` | 0.00062 | 0.0218 |
| 17 | `time__is_friday` | 0.00014 | 0.0471 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_24` | 7.57 ⚠️ |
| `ichimoku__tk_spread` | 5.97 ⚠️ |
| `swing_position__dist_to_high_8` | 3.25 ✅ |
| `ichimoku__price_to_cloud_bot` | 3.06 ✅ |
| `time__hours_to_friday_8utc` | 2.59 ✅ |
| `time__dow_sin` | 2.33 ✅ |
| `swing_position__swing_pos_240` | 2.10 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.97 ✅ |
| `time__is_friday` | 1.96 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.90 ✅ |
| `time__dow_cos` | 1.83 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 1.63 ✅ |
| `volume__cmf_50` | 1.54 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.47 ✅ |
| `macd_extended__hist_energy_20` | 1.30 ✅ |
| `microstructure__body_ratio` | 1.20 ✅ |
| `regime__ret_kurt_50` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.04154, top_mi=0.0682, max_vif=7.57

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

![joint_microstructure_body_ratio](plots/joint_microstructure_body_ratio.png)

![joint_swing_position_dist_to_high_24](plots/joint_swing_position_dist_to_high_24.png)
