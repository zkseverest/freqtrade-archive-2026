# Feature Lab: mp_20260523_122830_QTUM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **182**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_20` | 0.09139 | 0.0590 |
| 2 | `momentum__cci_21` | 0.02790 | 0.0843 |
| 3 | `swing_position__dist_to_high_24` | 0.01326 | 0.0370 |
| 4 | `volume__vol_ratio_50` | 0.01062 | 0.1127 |
| 5 | `time__dom_sin` | 0.01025 | 0.0929 |
| 6 | `microstructure__close_position` | 0.00903 | 0.0411 |
| 7 | `time__hour_cos` | 0.00585 | 0.0310 |
| 8 | `swing_position__dist_to_low_24` | 0.00555 | 0.0763 |
| 9 | `time__dow_cos` | 0.00546 | 0.0645 |
| 10 | `trend__supertrend_dir` | 0.00391 | 0.0482 |
| 11 | `volume__obv` | 0.00360 | 0.0685 |
| 12 | `macd_extended__divergence_10` | 0.00322 | 0.0853 |
| 13 | `sequence_patterns__same_dir_count_3` | 0.00304 | 0.0979 |
| 14 | `trend__macd` | 0.00225 | 0.0224 |
| 15 | `microstructure__true_range_rel` | 0.00219 | 0.0336 |
| 16 | `time__hour_sin` | 0.00204 | 0.0496 |
| 17 | `volume__vol_zscore_100` | 0.00176 | 0.0288 |
| 18 | `volume__vol_ratio_20` | 0.00171 | 0.0369 |
| 19 | `returns__cum_ret_5` | 0.00164 | 0.0404 |
| 20 | `regime__vol_regime` | 0.00087 | 0.0201 |
| 21 | `sequence_patterns__is_wr4` | 0.00047 | 0.0304 |
| 22 | `sequence_patterns__dir_signature_4` | 0.00038 | 0.0262 |
| 23 | `sequence_patterns__same_dir_count_8` | 0.00004 | 0.0205 |
| 24 | `time__month_cos` | 0.00002 | 0.0314 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume__vol_ratio_50` | 9.60 ⚠️ |
| `volume__vol_ratio_20` | 5.80 ⚠️ |
| `volume__vol_zscore_100` | 4.60 ✅ |
| `trend__macd` | 3.97 ✅ |
| `swing_position__dist_to_low_24` | 2.86 ✅ |
| `swing_position__dist_to_high_24` | 2.86 ✅ |
| `microstructure__cvd_change_20` | 2.65 ✅ |
| `microstructure__true_range_rel` | 2.13 ✅ |
| `sequence_patterns__same_dir_count_8` | 2.09 ✅ |
| `momentum__cci_21` | 1.98 ✅ |
| `sequence_patterns__dir_signature_4` | 1.88 ✅ |
| `returns__cum_ret_5` | 1.85 ✅ |
| `trend__supertrend_dir` | 1.84 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.48 ✅ |
| `volume__obv` | 1.35 ✅ |
| `regime__vol_regime` | 1.34 ✅ |
| `microstructure__close_position` | 1.32 ✅ |
| `time__month_cos` | 1.30 ✅ |
| `sequence_patterns__is_wr4` | 1.22 ✅ |
| `macd_extended__divergence_10` | 1.18 ✅ |
| `time__dom_sin` | 1.13 ✅ |
| `time__dow_cos` | 1.10 ✅ |
| `time__hour_sin` | 1.09 ✅ |
| `time__hour_cos` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.09139, top_mi=0.1127, max_vif=9.60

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

![joint_microstructure_cvd_change_20](plots/joint_microstructure_cvd_change_20.png)

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_swing_position_dist_to_high_24](plots/joint_swing_position_dist_to_high_24.png)
