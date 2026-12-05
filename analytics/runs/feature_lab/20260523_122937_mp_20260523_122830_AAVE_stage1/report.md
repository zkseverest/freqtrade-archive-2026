# Feature Lab: mp_20260523_122830_AAVE_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_kurt_50` | 0.00920 | 0.0325 |
| 2 | `multi_timeframe__4h_atr_pct` | 0.00914 | 0.4227 |
| 3 | `regime__ret_skew_50` | 0.00699 | 0.0225 |
| 4 | `regime__trend_strength_100` | 0.00658 | 0.0170 |
| 5 | `multi_timeframe__1d_atr_pct` | 0.00630 | 0.1897 |
| 6 | `regime__hurst_50` | 0.00581 | 0.0155 |
| 7 | `multi_timeframe__4h_adx` | 0.00527 | 0.4229 |
| 8 | `regime__choppiness_28` | 0.00436 | 0.0174 |
| 9 | `volatility__bb_width_50` | 0.00397 | 0.0229 |
| 10 | `time__dow_sin` | 0.00374 | 0.0191 |
| 11 | `regime__vol_regime` | 0.00309 | 0.0122 |
| 12 | `volume__obv_change_50` | 0.00124 | 0.0262 |
| 13 | `multi_timeframe__1d_ema_dist_20` | 0.00122 | 0.1871 |
| 14 | `returns__autocorr_1_50` | 0.00114 | 0.0130 |
| 15 | `time__is_asia` | 0.00076 | 0.0283 |
| 16 | `sequence_patterns__hl_count_10` | 0.00070 | 0.0120 |
| 17 | `time__is_monday` | 0.00064 | 0.0121 |
| 18 | `sequence_patterns__range_expansion_10_50` | 0.00025 | 0.0172 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 7.01 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 6.38 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 4.64 ✅ |
| `regime__trend_strength_100` | 3.70 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.90 ✅ |
| `regime__vol_regime` | 2.62 ✅ |
| `volatility__bb_width_50` | 2.60 ✅ |
| `regime__hurst_50` | 1.67 ✅ |
| `regime__choppiness_28` | 1.64 ✅ |
| `returns__autocorr_1_50` | 1.44 ✅ |
| `regime__ret_skew_50` | 1.29 ✅ |
| `multi_timeframe__4h_adx` | 1.28 ✅ |
| `regime__ret_kurt_50` | 1.27 ✅ |
| `time__is_monday` | 1.17 ✅ |
| `time__dow_sin` | 1.11 ✅ |
| `sequence_patterns__hl_count_10` | 1.03 ✅ |
| `time__is_asia` | 1.01 ✅ |
| `volume__obv_change_50` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.00920, top_mi=0.4229, max_vif=7.01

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)
