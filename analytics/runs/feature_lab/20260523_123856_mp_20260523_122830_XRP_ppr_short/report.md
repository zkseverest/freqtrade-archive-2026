# Feature Lab: mp_20260523_122830_XRP_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **171**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_50` | 0.02113 | 0.0592 |
| 2 | `multi_timeframe__4h_adx` | 0.02070 | 0.0598 |
| 3 | `swing_position__dist_to_low_12` | 0.02055 | 0.0417 |
| 4 | `microstructure__open_position` | 0.01870 | 0.0725 |
| 5 | `time__dom_sin` | 0.01268 | 0.0867 |
| 6 | `macd_extended__hist_energy_20` | 0.01145 | 0.0463 |
| 7 | `momentum__stoch_d_14` | 0.00819 | 0.0676 |
| 8 | `microstructure__cvd_rel_20` | 0.00721 | 0.0301 |
| 9 | `sequence_patterns__dir_signature_8` | 0.00527 | 0.0853 |
| 10 | `volatility__realized_vol_10` | 0.00497 | 0.0582 |
| 11 | `trend__ema_dist_10` | 0.00446 | 0.0193 |
| 12 | `macd_extended__macd_zscore_50` | 0.00319 | 0.0318 |
| 13 | `regime__ret_skew_50` | 0.00283 | 0.0474 |
| 14 | `swing_position__dist_to_high_48` | 0.00272 | 0.0661 |
| 15 | `macd_extended__hist_velocity` | 0.00220 | 0.0426 |
| 16 | `sequence_patterns__hl_count_20` | 0.00194 | 0.0281 |
| 17 | `time__is_us` | 0.00137 | 0.0359 |
| 18 | `multi_timeframe__4h_atr_pct` | 0.00126 | 0.0862 |
| 19 | `swing_position__dist_to_high_120` | 0.00070 | 0.0623 |
| 20 | `macd_extended__divergence_10` | 0.00067 | 0.0509 |
| 21 | `volume__vol_zscore_100` | 0.00054 | 0.0611 |
| 22 | `trend__ema_spread_50_200` | 0.00051 | 0.0206 |
| 23 | `multi_timeframe__4h_price_vs_ema200` | 0.00049 | 0.0316 |
| 24 | `swing_position__dist_to_low_8` | 0.00045 | 0.0287 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_low_12` | 7.08 ⚠️ |
| `trend__ema_spread_50_200` | 6.99 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 5.78 ⚠️ |
| `swing_position__dist_to_low_8` | 5.34 ⚠️ |
| `momentum__stoch_d_14` | 4.41 ✅ |
| `trend__ema_dist_10` | 4.19 ✅ |
| `macd_extended__macd_zscore_50` | 4.03 ✅ |
| `macd_extended__hist_velocity` | 3.67 ✅ |
| `volatility__realized_vol_10` | 3.64 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.24 ✅ |
| `macd_extended__hist_energy_20` | 3.14 ✅ |
| `microstructure__cvd_rel_20` | 3.00 ✅ |
| `swing_position__dist_to_high_48` | 2.60 ✅ |
| `microstructure__cvd_change_50` | 2.53 ✅ |
| `swing_position__dist_to_high_120` | 2.50 ✅ |
| `sequence_patterns__hl_count_20` | 2.02 ✅ |
| `volume__vol_zscore_100` | 1.80 ✅ |
| `multi_timeframe__4h_adx` | 1.43 ✅ |
| `macd_extended__divergence_10` | 1.40 ✅ |
| `regime__ret_skew_50` | 1.39 ✅ |
| `time__is_us` | 1.36 ✅ |
| `sequence_patterns__dir_signature_8` | 1.30 ✅ |
| `microstructure__open_position` | 1.24 ✅ |
| `time__dom_sin` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02113, top_mi=0.0867, max_vif=7.08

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_swing_position_dist_to_low_12](plots/joint_swing_position_dist_to_low_12.png)
