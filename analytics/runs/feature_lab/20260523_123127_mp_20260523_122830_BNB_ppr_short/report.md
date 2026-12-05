# Feature Lab: mp_20260523_122830_BNB_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__cci_28` | 0.01661 | 0.0563 |
| 2 | `swing_position__dist_to_high_48` | 0.01469 | 0.0310 |
| 3 | `regime__choppiness_28` | 0.01446 | 0.0327 |
| 4 | `returns__logret_lag_5` | 0.01184 | 0.0210 |
| 5 | `momentum__stoch_d_9` | 0.01054 | 0.0658 |
| 6 | `macd_extended__hist_acceleration` | 0.01046 | 0.0641 |
| 7 | `swing_position__dist_to_high_8` | 0.00849 | 0.0617 |
| 8 | `sequence_patterns__same_dir_count_8` | 0.00810 | 0.0942 |
| 9 | `trend__adx_14` | 0.00760 | 0.0371 |
| 10 | `volatility__realized_vol_10` | 0.00684 | 0.0202 |
| 11 | `volatility__realized_vol_60` | 0.00586 | 0.0279 |
| 12 | `sequence_patterns__hl_count_5` | 0.00346 | 0.0567 |
| 13 | `sequence_patterns__dir_signature_4` | 0.00337 | 0.0469 |
| 14 | `volume__mfi_14` | 0.00279 | 0.0698 |
| 15 | `swing_position__dist_to_low_24` | 0.00276 | 0.0373 |
| 16 | `returns__zscore_20` | 0.00273 | 0.0481 |
| 17 | `volume__eom_14` | 0.00269 | 0.0195 |
| 18 | `macd_extended__hist_persistence` | 0.00207 | 0.0459 |
| 19 | `swing_position__dist_to_low_120` | 0.00165 | 0.0526 |
| 20 | `microstructure__gap_filled` | 0.00149 | 0.0768 |
| 21 | `trend__dmn_28` | 0.00146 | 0.0510 |
| 22 | `trend__ema_dist_100` | 0.00137 | 0.0642 |
| 23 | `swing_position__dist_to_low_48` | 0.00104 | 0.0300 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 6.97 ⚠️ |
| `swing_position__dist_to_low_24` | 5.94 ⚠️ |
| `momentum__stoch_d_9` | 5.70 ⚠️ |
| `trend__dmn_28` | 5.12 ⚠️ |
| `volatility__realized_vol_60` | 5.09 ⚠️ |
| `volatility__realized_vol_10` | 5.00 ⚠️ |
| `trend__ema_dist_100` | 4.41 ✅ |
| `swing_position__dist_to_low_48` | 4.37 ✅ |
| `regime__choppiness_28` | 3.35 ✅ |
| `momentum__cci_28` | 3.26 ✅ |
| `volume__mfi_14` | 3.24 ✅ |
| `swing_position__dist_to_high_8` | 3.15 ✅ |
| `volume__eom_14` | 2.82 ✅ |
| `swing_position__dist_to_high_48` | 2.66 ✅ |
| `sequence_patterns__same_dir_count_8` | 2.45 ✅ |
| `macd_extended__hist_acceleration` | 2.31 ✅ |
| `trend__adx_14` | 2.28 ✅ |
| `swing_position__dist_to_low_120` | 2.07 ✅ |
| `sequence_patterns__hl_count_5` | 1.69 ✅ |
| `sequence_patterns__dir_signature_4` | 1.68 ✅ |
| `returns__logret_lag_5` | 1.32 ✅ |
| `microstructure__gap_filled` | 1.07 ✅ |
| `macd_extended__hist_persistence` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01661, top_mi=0.0942, max_vif=6.97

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

![joint_momentum_cci_28](plots/joint_momentum_cci_28.png)

![joint_regime_choppiness_28](plots/joint_regime_choppiness_28.png)

![joint_swing_position_dist_to_high_48](plots/joint_swing_position_dist_to_high_48.png)
