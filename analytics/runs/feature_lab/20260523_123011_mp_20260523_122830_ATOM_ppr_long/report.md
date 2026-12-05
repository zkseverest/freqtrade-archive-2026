# Feature Lab: mp_20260523_122830_ATOM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns__range_expansion_10_50` | 0.02631 | 0.0264 |
| 2 | `regime__hurst_50` | 0.02411 | 0.0356 |
| 3 | `ichimoku__chikou_vs_cloud_bot_26` | 0.01932 | 0.0669 |
| 4 | `multi_timeframe__4h_adx` | 0.01814 | 0.0277 |
| 5 | `volatility__bb_width_20` | 0.01007 | 0.0832 |
| 6 | `volatility__realized_vol_60` | 0.00897 | 0.0382 |
| 7 | `volatility__atr_ratio_200` | 0.00836 | 0.1139 |
| 8 | `sequence_patterns__hl_count_5` | 0.00770 | 0.0225 |
| 9 | `swing_position__dist_to_high_48` | 0.00628 | 0.0529 |
| 10 | `time__is_asia` | 0.00424 | 0.0924 |
| 11 | `returns__cum_ret_50` | 0.00313 | 0.0314 |
| 12 | `regime__trend_strength_100` | 0.00308 | 0.0226 |
| 13 | `sequence_patterns__hl_count_20` | 0.00222 | 0.0179 |
| 14 | `swing_position__dist_to_high_120` | 0.00188 | 0.0265 |
| 15 | `trend__dmn_28` | 0.00142 | 0.0393 |
| 16 | `trend__ema_dist_20` | 0.00097 | 0.0241 |
| 17 | `momentum__rsi_7` | 0.00093 | 0.0279 |
| 18 | `volatility__gk_vol_30` | 0.00074 | 0.0919 |
| 19 | `time__hour_sin` | 0.00057 | 0.0222 |
| 20 | `sequence_patterns__lh_count_20` | 0.00050 | 0.0583 |
| 21 | `sequence_patterns__is_wr7` | 0.00024 | 0.0337 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_20` | 7.64 ⚠️ |
| `returns__cum_ret_50` | 7.58 ⚠️ |
| `ichimoku__chikou_vs_cloud_bot_26` | 7.28 ⚠️ |
| `momentum__rsi_7` | 5.61 ⚠️ |
| `regime__trend_strength_100` | 5.48 ⚠️ |
| `volatility__gk_vol_30` | 5.04 ⚠️ |
| `swing_position__dist_to_high_48` | 5.02 ⚠️ |
| `volatility__atr_ratio_200` | 5.02 ⚠️ |
| `trend__dmn_28` | 4.40 ✅ |
| `volatility__realized_vol_60` | 4.19 ✅ |
| `volatility__bb_width_20` | 4.08 ✅ |
| `swing_position__dist_to_high_120` | 4.04 ✅ |
| `sequence_patterns__lh_count_20` | 2.93 ✅ |
| `sequence_patterns__hl_count_20` | 2.61 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.59 ✅ |
| `time__hour_sin` | 2.03 ✅ |
| `multi_timeframe__4h_adx` | 2.00 ✅ |
| `time__is_asia` | 1.97 ✅ |
| `sequence_patterns__hl_count_5` | 1.65 ✅ |
| `regime__hurst_50` | 1.34 ✅ |
| `sequence_patterns__is_wr7` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02631, top_mi=0.1139, max_vif=7.64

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

![joint_ichimoku_chikou_vs_cloud_bot_26](plots/joint_ichimoku_chikou_vs_cloud_bot_26.png)

![joint_regime_hurst_50](plots/joint_regime_hurst_50.png)

![joint_sequence_patterns_range_expansion_10_50](plots/joint_sequence_patterns_range_expansion_10_50.png)
