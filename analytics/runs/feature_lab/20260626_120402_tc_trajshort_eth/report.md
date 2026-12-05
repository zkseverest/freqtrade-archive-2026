# Feature Lab: tc_trajshort_eth

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__is_sunday` | 0.04057 | 0.0422 |
| 2 | `volatility__bb_width_20` | 0.03955 | 0.0616 |
| 3 | `ichimoku__cloud_thickness` | 0.03863 | 0.0614 |
| 4 | `smart_money__bos_high_dist_10` | 0.02672 | 0.0938 |
| 5 | `strategy_metrics__vov_24` | 0.02409 | 0.0558 |
| 6 | `smart_money__fvg_bull_count_50` | 0.02175 | 0.0732 |
| 7 | `levels__dist_pwl` | 0.01514 | 0.0808 |
| 8 | `smart_money__fvg_bear_count_30` | 0.01454 | 0.1034 |
| 9 | `returns__autocorr_1_20` | 0.01332 | 0.0580 |
| 10 | `strategy_metrics__cur_dd_168` | 0.01183 | 0.0532 |
| 11 | `smart_money__ob_bear_dist` | 0.00843 | 0.0508 |
| 12 | `sequence_patterns__hl_count_5` | 0.00829 | 0.0583 |
| 13 | `macd_extended__hist_acceleration` | 0.00591 | 0.0806 |
| 14 | `returns__logret_lag_3` | 0.00590 | 0.0543 |
| 15 | `trend__macd` | 0.00370 | 0.0560 |
| 16 | `microstructure__cvd_change_20` | 0.00168 | 0.1374 |
| 17 | `time__dow_sin` | 0.00157 | 0.0738 |
| 18 | `ichimoku__price_to_cloud_bot` | 0.00155 | 0.0592 |
| 19 | `volume__eom_14` | 0.00113 | 0.1133 |
| 20 | `smart_money__fvg_bear_count_50` | 0.00086 | 0.0455 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__macd` | 7.03 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 4.47 ✅ |
| `strategy_metrics__cur_dd_168` | 2.80 ✅ |
| `smart_money__fvg_bear_count_30` | 2.71 ✅ |
| `volume__eom_14` | 2.10 ✅ |
| `smart_money__bos_high_dist_10` | 2.06 ✅ |
| `microstructure__cvd_change_20` | 2.05 ✅ |
| `smart_money__fvg_bear_count_50` | 1.95 ✅ |
| `smart_money__fvg_bull_count_50` | 1.79 ✅ |
| `volatility__bb_width_20` | 1.31 ✅ |
| `levels__dist_pwl` | 1.30 ✅ |
| `returns__logret_lag_3` | 1.17 ✅ |
| `macd_extended__hist_acceleration` | 1.16 ✅ |
| `sequence_patterns__hl_count_5` | 1.13 ✅ |
| `returns__autocorr_1_20` | 1.12 ✅ |
| `strategy_metrics__vov_24` | 1.10 ✅ |
| `time__dow_sin` | 1.10 ✅ |
| `time__is_sunday` | 1.07 ✅ |
| `ichimoku__cloud_thickness` | 1.07 ✅ |
| `smart_money__ob_bear_dist` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04057, top_mi=0.1374, max_vif=7.03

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_time_is_sunday](plots/joint_time_is_sunday.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)
