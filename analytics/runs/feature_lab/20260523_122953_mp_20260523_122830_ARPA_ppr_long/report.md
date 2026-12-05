# Feature Lab: mp_20260523_122830_ARPA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **216**
- After correlation prune: **181**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.01878 | 0.0243 |
| 2 | `sequence_patterns__outside_bar_density_20` | 0.01466 | 0.0353 |
| 3 | `volume__mfi_28` | 0.01294 | 0.0553 |
| 4 | `regime__trend_strength_50` | 0.01214 | 0.0530 |
| 5 | `macd_extended__bars_since_hist_flip` | 0.00978 | 0.0259 |
| 6 | `ichimoku__senkou_a_vs_b` | 0.00854 | 0.0267 |
| 7 | `trend__ema_spread_50_200` | 0.00667 | 0.0325 |
| 8 | `trend__adx_28` | 0.00665 | 0.0683 |
| 9 | `regime__ret_kurt_50` | 0.00526 | 0.0253 |
| 10 | `ichimoku__chikou_dist` | 0.00522 | 0.0530 |
| 11 | `time__is_us` | 0.00426 | 0.0400 |
| 12 | `sequence_patterns__ll_count_10` | 0.00415 | 0.0674 |
| 13 | `sequence_patterns__hh_count_10` | 0.00260 | 0.0829 |
| 14 | `sequence_patterns__ll_count_5` | 0.00219 | 0.0647 |
| 15 | `trend__macd` | 0.00194 | 0.0322 |
| 16 | `time__is_friday` | 0.00160 | 0.0894 |
| 17 | `returns__zscore_100` | 0.00153 | 0.0666 |
| 18 | `multi_timeframe__1d_trend` | 0.00128 | 0.0314 |
| 19 | `microstructure__true_range_rel` | 0.00075 | 0.0318 |
| 20 | `sequence_patterns__inside_bar_density_10` | 0.00057 | 0.0682 |
| 21 | `trend__dmn_14` | 0.00015 | 0.0576 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_50` | 6.32 ⚠️ |
| `returns__zscore_100` | 6.23 ⚠️ |
| `trend__macd` | 5.12 ⚠️ |
| `sequence_patterns__ll_count_10` | 5.12 ⚠️ |
| `ichimoku__chikou_dist` | 4.61 ✅ |
| `sequence_patterns__hh_count_10` | 4.50 ✅ |
| `trend__ema_spread_50_200` | 4.27 ✅ |
| `volume__mfi_28` | 3.24 ✅ |
| `trend__dmn_14` | 3.13 ✅ |
| `sequence_patterns__inside_bar_density_10` | 2.71 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.97 ✅ |
| `multi_timeframe__1d_trend` | 1.81 ✅ |
| `sequence_patterns__ll_count_5` | 1.73 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.71 ✅ |
| `microstructure__true_range_rel` | 1.49 ✅ |
| `time__is_us` | 1.22 ✅ |
| `regime__ret_kurt_50` | 1.17 ✅ |
| `trend__adx_28` | 1.17 ✅ |
| `returns__autocorr_1_50` | 1.16 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.15 ✅ |
| `time__is_friday` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01878, top_mi=0.0894, max_vif=6.32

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

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_sequence_patterns_outside_bar_density_20](plots/joint_sequence_patterns_outside_bar_density_20.png)

![joint_volume_mfi_28](plots/joint_volume_mfi_28.png)
