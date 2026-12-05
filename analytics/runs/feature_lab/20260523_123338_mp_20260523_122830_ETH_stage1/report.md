# Feature Lab: mp_20260523_122830_ETH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **185**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv` | 0.02183 | 0.0571 |
| 2 | `volatility__realized_vol_60` | 0.01374 | 0.0797 |
| 3 | `regime__ret_kurt_50` | 0.01180 | 0.0464 |
| 4 | `multi_timeframe__1d_atr_pct` | 0.00922 | 0.2264 |
| 5 | `volatility__realized_vol_10` | 0.00507 | 0.0172 |
| 6 | `regime__ret_skew_50` | 0.00380 | 0.0356 |
| 7 | `sequence_patterns__outside_bar_density_20` | 0.00331 | 0.0108 |
| 8 | `multi_timeframe__4h_adx` | 0.00316 | 0.4340 |
| 9 | `swing_position__swing_pos_240` | 0.00283 | 0.0118 |
| 10 | `sequence_patterns__range_expansion_5_20` | 0.00225 | 0.0122 |
| 11 | `volatility__bb_width_50` | 0.00193 | 0.0268 |
| 12 | `trend__adx_28` | 0.00133 | 0.0145 |
| 13 | `swing_position__dist_to_low_48` | 0.00090 | 0.0201 |
| 14 | `time__hours_to_friday_8utc` | 0.00086 | 0.0366 |
| 15 | `multi_timeframe__1d_trend` | 0.00073 | 0.2274 |
| 16 | `swing_position__swing_pos_120` | 0.00059 | 0.0107 |
| 17 | `regime__trend_strength_50` | 0.00044 | 0.0178 |
| 18 | `microstructure__lower_wick_ratio` | 0.00006 | 0.0109 |
| 19 | `sequence_patterns__is_wr7` | 0.00004 | 0.0100 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_120` | 4.97 ✅ |
| `volatility__realized_vol_60` | 4.89 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.77 ✅ |
| `multi_timeframe__1d_trend` | 4.46 ✅ |
| `swing_position__swing_pos_240` | 3.99 ✅ |
| `volatility__bb_width_50` | 3.63 ✅ |
| `trend__adx_28` | 2.83 ✅ |
| `regime__trend_strength_50` | 2.63 ✅ |
| `volatility__realized_vol_10` | 2.33 ✅ |
| `swing_position__dist_to_low_48` | 2.30 ✅ |
| `multi_timeframe__4h_adx` | 2.17 ✅ |
| `volume__obv` | 2.09 ✅ |
| `regime__ret_skew_50` | 1.60 ✅ |
| `regime__ret_kurt_50` | 1.33 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.31 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.05 ✅ |
| `sequence_patterns__is_wr7` | 1.03 ✅ |
| `microstructure__lower_wick_ratio` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02183, top_mi=0.4340, max_vif=4.97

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

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)

![joint_volume_obv](plots/joint_volume_obv.png)
