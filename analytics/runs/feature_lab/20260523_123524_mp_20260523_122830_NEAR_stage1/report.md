# Feature Lab: mp_20260523_122830_NEAR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_cos` | 0.01965 | 0.0170 |
| 2 | `trend__ema_spread_50_200` | 0.01833 | 0.0147 |
| 3 | `regime__ret_kurt_50` | 0.01258 | 0.0307 |
| 4 | `volatility__realized_vol_60` | 0.00973 | 0.0471 |
| 5 | `regime__ret_skew_50` | 0.00968 | 0.0233 |
| 6 | `time__dom_sin` | 0.00777 | 0.0214 |
| 7 | `multi_timeframe__4h_adx` | 0.00762 | 0.4351 |
| 8 | `multi_timeframe__1d_atr_pct` | 0.00700 | 0.1914 |
| 9 | `sequence_patterns__trend_structure_20` | 0.00607 | 0.0144 |
| 10 | `sequence_patterns__range_expansion_5_20` | 0.00278 | 0.0160 |
| 11 | `returns__autocorr_1_50` | 0.00257 | 0.0137 |
| 12 | `multi_timeframe__4h_price_vs_ema200` | 0.00200 | 0.4279 |
| 13 | `volume__obv` | 0.00152 | 0.0726 |
| 14 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00055 | 0.0207 |
| 15 | `volatility__gk_vol_10` | 0.00054 | 0.0202 |
| 16 | `returns__cum_ret_50` | 0.00010 | 0.0133 |
| 17 | `momentum__roc_10` | 0.00005 | 0.0154 |
| 18 | `microstructure__direction` | 0.00004 | 0.0134 |
| 19 | `regime__choppiness_28` | 0.00004 | 0.0126 |
| 20 | `volume__vol_ratio_20` | 0.00003 | 0.0128 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_price_vs_ema200` | 6.16 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.48 ⚠️ |
| `trend__ema_spread_50_200` | 4.33 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.70 ✅ |
| `volatility__realized_vol_60` | 3.37 ✅ |
| `returns__cum_ret_50` | 2.33 ✅ |
| `volatility__gk_vol_10` | 2.06 ✅ |
| `momentum__roc_10` | 1.74 ✅ |
| `sequence_patterns__trend_structure_20` | 1.70 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.46 ✅ |
| `regime__ret_kurt_50` | 1.43 ✅ |
| `regime__ret_skew_50` | 1.37 ✅ |
| `multi_timeframe__4h_adx` | 1.34 ✅ |
| `volume__vol_ratio_20` | 1.33 ✅ |
| `regime__choppiness_28` | 1.26 ✅ |
| `volume__obv` | 1.25 ✅ |
| `returns__autocorr_1_50` | 1.18 ✅ |
| `time__dom_cos` | 1.17 ✅ |
| `time__dom_sin` | 1.09 ✅ |
| `microstructure__direction` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01965, top_mi=0.4351, max_vif=6.16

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_trend_ema_spread_50_200](plots/joint_trend_ema_spread_50_200.png)
