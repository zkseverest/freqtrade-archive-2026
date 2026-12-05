# Feature Lab: mp_20260523_122830_LINK_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **171**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__vol_ratio_20` | 0.05195 | 0.0713 |
| 2 | `regime__ret_kurt_50` | 0.03922 | 0.0667 |
| 3 | `ichimoku__tk_spread` | 0.03593 | 0.0335 |
| 4 | `microstructure__body_ratio` | 0.01085 | 0.0634 |
| 5 | `volume__vol_zscore_50` | 0.00948 | 0.0614 |
| 6 | `trend__macd` | 0.00494 | 0.0394 |
| 7 | `swing_position__dist_to_high_120` | 0.00465 | 0.0382 |
| 8 | `swing_position__dist_to_low_16` | 0.00443 | 0.0412 |
| 9 | `swing_position__dist_to_high_240` | 0.00421 | 0.0323 |
| 10 | `regime__vol_regime` | 0.00399 | 0.0473 |
| 11 | `regime__hurst_50` | 0.00230 | 0.0397 |
| 12 | `sequence_patterns__is_wr4` | 0.00224 | 0.0689 |
| 13 | `momentum__willr_14` | 0.00218 | 0.0432 |
| 14 | `swing_position__dist_to_high_16` | 0.00218 | 0.0593 |
| 15 | `time__month_cos` | 0.00166 | 0.0322 |
| 16 | `macd_extended__macd_zscore_50` | 0.00113 | 0.0863 |
| 17 | `sequence_patterns__inside_bar_density_20` | 0.00111 | 0.0786 |
| 18 | `time__dow_cos` | 0.00086 | 0.0335 |
| 19 | `time__is_weekend` | 0.00081 | 0.0825 |
| 20 | `microstructure__true_range_rel` | 0.00079 | 0.0330 |
| 21 | `microstructure__gap_filled` | 0.00058 | 0.0454 |
| 22 | `macd_extended__divergence_10` | 0.00034 | 0.0393 |
| 23 | `sequence_patterns__is_nr4` | 0.00033 | 0.0367 |
| 24 | `sequence_patterns__hl_count_10` | 0.00016 | 0.0406 |
| 25 | `time__hour_cos` | 0.00009 | 0.0527 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__willr_14` | 9.11 ⚠️ |
| `swing_position__dist_to_high_16` | 6.78 ⚠️ |
| `volume__vol_zscore_50` | 6.07 ⚠️ |
| `volume__vol_ratio_20` | 5.84 ⚠️ |
| `swing_position__dist_to_low_16` | 4.54 ✅ |
| `macd_extended__macd_zscore_50` | 3.94 ✅ |
| `trend__macd` | 3.74 ✅ |
| `swing_position__dist_to_high_120` | 3.42 ✅ |
| `ichimoku__tk_spread` | 3.31 ✅ |
| `swing_position__dist_to_high_240` | 2.72 ✅ |
| `microstructure__true_range_rel` | 2.68 ✅ |
| `regime__vol_regime` | 2.19 ✅ |
| `sequence_patterns__hl_count_10` | 2.17 ✅ |
| `time__is_weekend` | 1.62 ✅ |
| `microstructure__body_ratio` | 1.34 ✅ |
| `time__dow_cos` | 1.32 ✅ |
| `sequence_patterns__is_wr4` | 1.32 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.26 ✅ |
| `regime__hurst_50` | 1.19 ✅ |
| `regime__ret_kurt_50` | 1.18 ✅ |
| `time__hour_cos` | 1.17 ✅ |
| `time__month_cos` | 1.15 ✅ |
| `sequence_patterns__is_nr4` | 1.14 ✅ |
| `macd_extended__divergence_10` | 1.13 ✅ |
| `microstructure__gap_filled` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.05195, top_mi=0.0863, max_vif=9.11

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_volume_vol_ratio_20](plots/joint_volume_vol_ratio_20.png)
