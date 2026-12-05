# Feature Lab: mp_20260523_122830_ZEC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__cmf_50` | 0.02600 | 0.0863 |
| 2 | `volume__vol_ratio_100` | 0.01860 | 0.0605 |
| 3 | `swing_position__swing_pos_48` | 0.00921 | 0.0260 |
| 4 | `regime__hurst_50` | 0.00887 | 0.0175 |
| 5 | `swing_position__dist_to_low_16` | 0.00693 | 0.0584 |
| 6 | `returns__ret_lag_13` | 0.00583 | 0.1145 |
| 7 | `volume__obv_change_10` | 0.00570 | 0.0210 |
| 8 | `sequence_patterns__outside_bar_density_10` | 0.00290 | 0.0660 |
| 9 | `returns__cum_ret_5` | 0.00277 | 0.0205 |
| 10 | `regime__ret_skew_50` | 0.00274 | 0.0593 |
| 11 | `swing_position__dist_to_low_120` | 0.00259 | 0.0161 |
| 12 | `microstructure__gap_filled` | 0.00245 | 0.0242 |
| 13 | `sequence_patterns__close_pos_in_3_range` | 0.00186 | 0.0182 |
| 14 | `regime__choppiness_28` | 0.00138 | 0.0274 |
| 15 | `momentum__rsi_50` | 0.00122 | 0.0535 |
| 16 | `sequence_patterns__trend_structure_10` | 0.00111 | 0.0317 |
| 17 | `sequence_patterns__is_nr4` | 0.00097 | 0.0328 |
| 18 | `sequence_patterns__inside_bar_density_10` | 0.00074 | 0.0513 |
| 19 | `sequence_patterns__is_wr7` | 0.00074 | 0.0233 |
| 20 | `sequence_patterns__hl_count_5` | 0.00069 | 0.0435 |
| 21 | `time__dow_sin` | 0.00067 | 0.0324 |
| 22 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00055 | 0.0347 |
| 23 | `ichimoku__chikou_above_price` | 0.00008 | 0.0328 |
| 24 | `time__month_sin` | 0.00007 | 0.0556 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 6.91 ⚠️ |
| `swing_position__swing_pos_48` | 6.02 ⚠️ |
| `swing_position__dist_to_low_16` | 4.30 ✅ |
| `swing_position__dist_to_low_120` | 2.93 ✅ |
| `sequence_patterns__trend_structure_10` | 2.91 ✅ |
| `ichimoku__chikou_above_price` | 2.61 ✅ |
| `sequence_patterns__hl_count_5` | 2.37 ✅ |
| `volume__cmf_50` | 2.12 ✅ |
| `returns__cum_ret_5` | 1.94 ✅ |
| `regime__choppiness_28` | 1.87 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.78 ✅ |
| `volume__vol_ratio_100` | 1.62 ✅ |
| `sequence_patterns__is_wr7` | 1.31 ✅ |
| `regime__hurst_50` | 1.30 ✅ |
| `volume__obv_change_10` | 1.29 ✅ |
| `regime__ret_skew_50` | 1.28 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.28 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.23 ✅ |
| `time__dow_sin` | 1.23 ✅ |
| `time__month_sin` | 1.22 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.19 ✅ |
| `sequence_patterns__is_nr4` | 1.16 ✅ |
| `microstructure__gap_filled` | 1.11 ✅ |
| `returns__ret_lag_13` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02600, top_mi=0.1145, max_vif=6.91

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

![joint_swing_position_swing_pos_48](plots/joint_swing_position_swing_pos_48.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)

![joint_volume_vol_ratio_100](plots/joint_volume_vol_ratio_100.png)
