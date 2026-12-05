# Feature Lab: mp_20260523_122830_BCH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_change_50` | 0.01889 | 0.0275 |
| 2 | `volume__obv_change_50` | 0.01430 | 0.0165 |
| 3 | `multi_timeframe__4h_adx` | 0.01360 | 0.4231 |
| 4 | `ichimoku__chikou_vs_cloud_top_26` | 0.01203 | 0.0142 |
| 5 | `regime__trend_strength_100` | 0.00915 | 0.0269 |
| 6 | `regime__ret_kurt_50` | 0.00588 | 0.0328 |
| 7 | `volume__obv` | 0.00400 | 0.0386 |
| 8 | `volatility__bb_width_50` | 0.00306 | 0.0214 |
| 9 | `regime__hurst_50` | 0.00230 | 0.0126 |
| 10 | `macd_extended__hist_energy_20` | 0.00129 | 0.0207 |
| 11 | `regime__trend_strength_50` | 0.00113 | 0.0148 |
| 12 | `multi_timeframe__1d_trend` | 0.00090 | 0.1916 |
| 13 | `volatility__realized_vol_10` | 0.00087 | 0.0210 |
| 14 | `returns__ret_lag_3` | 0.00060 | 0.0147 |
| 15 | `time__is_weekend` | 0.00039 | 0.0161 |
| 16 | `regime__ret_skew_50` | 0.00030 | 0.0329 |
| 17 | `sequence_patterns__is_wr7` | 0.00012 | 0.0184 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_50` | 4.24 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 3.73 ✅ |
| `regime__trend_strength_100` | 2.87 ✅ |
| `macd_extended__hist_energy_20` | 2.17 ✅ |
| `volatility__bb_width_50` | 2.09 ✅ |
| `microstructure__cvd_change_50` | 2.06 ✅ |
| `regime__ret_skew_50` | 1.85 ✅ |
| `regime__hurst_50` | 1.51 ✅ |
| `regime__ret_kurt_50` | 1.51 ✅ |
| `volatility__realized_vol_10` | 1.44 ✅ |
| `multi_timeframe__1d_trend` | 1.41 ✅ |
| `volume__obv` | 1.22 ✅ |
| `multi_timeframe__4h_adx` | 1.14 ✅ |
| `time__is_weekend` | 1.06 ✅ |
| `returns__ret_lag_3` | 1.04 ✅ |
| `volume__obv_change_50` | 1.01 ✅ |
| `sequence_patterns__is_wr7` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.01889, top_mi=0.4231, max_vif=4.24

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

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
