# Feature Lab: mp_20260523_122830_ATOM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **226**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_atr_pct` | 0.01446 | 0.4101 |
| 2 | `regime__vol_regime` | 0.00891 | 0.0249 |
| 3 | `volatility__realized_vol_10` | 0.00751 | 0.0404 |
| 4 | `volume__obv` | 0.00659 | 0.0357 |
| 5 | `volume__eom_14` | 0.00411 | 0.0258 |
| 6 | `multi_timeframe__1d_trend` | 0.00332 | 0.1893 |
| 7 | `sequence_patterns__lh_count_10` | 0.00318 | 0.0112 |
| 8 | `multi_timeframe__4h_ema_dist_20` | 0.00245 | 0.4112 |
| 9 | `trend__adx_28` | 0.00225 | 0.0173 |
| 10 | `swing_position__swing_pos_120` | 0.00194 | 0.0205 |
| 11 | `swing_position__swing_pos_240` | 0.00194 | 0.0190 |
| 12 | `microstructure__vwap_dist_24` | 0.00109 | 0.0168 |
| 13 | `sequence_patterns__inside_bar_density_10` | 0.00093 | 0.0111 |
| 14 | `time__is_europe` | 0.00065 | 0.0231 |
| 15 | `trend__ema_spread_50_200` | 0.00064 | 0.0316 |
| 16 | `regime__trend_strength_50` | 0.00062 | 0.0131 |
| 17 | `time__is_asia` | 0.00018 | 0.0148 |
| 18 | `time__hour_sin` | 0.00000 | 0.0135 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_ema_dist_20` | 9.30 ⚠️ |
| `volatility__realized_vol_10` | 7.46 ⚠️ |
| `regime__trend_strength_50` | 7.14 ⚠️ |
| `swing_position__swing_pos_240` | 5.54 ⚠️ |
| `swing_position__swing_pos_120` | 5.47 ⚠️ |
| `trend__ema_spread_50_200` | 5.23 ⚠️ |
| `regime__vol_regime` | 4.87 ✅ |
| `microstructure__vwap_dist_24` | 4.45 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.93 ✅ |
| `time__is_asia` | 3.43 ✅ |
| `time__hour_sin` | 3.15 ✅ |
| `volume__eom_14` | 2.93 ✅ |
| `multi_timeframe__1d_trend` | 2.75 ✅ |
| `sequence_patterns__lh_count_10` | 2.12 ✅ |
| `time__is_europe` | 2.07 ✅ |
| `volume__obv` | 1.97 ✅ |
| `trend__adx_28` | 1.20 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01446, top_mi=0.4112, max_vif=9.30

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

![joint_regime_vol_regime](plots/joint_regime_vol_regime.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
