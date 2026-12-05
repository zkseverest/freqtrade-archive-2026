# Feature Lab: tc_trajshort_ob_xmr

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **311**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_round_c` | 0.04237 | 0.0530 |
| 2 | `volume__cmf_20` | 0.02154 | 0.0504 |
| 3 | `smart_money__ob_bull_age` | 0.01931 | 0.0379 |
| 4 | `time__hours_to_friday_8utc` | 0.01224 | 0.0550 |
| 5 | `prediction_proxy__ppx_momentum_96` | 0.01089 | 0.0852 |
| 6 | `sequence_patterns__inside_bar_density_20` | 0.00943 | 0.0753 |
| 7 | `smart_money__ob_bear_dist` | 0.00805 | 0.0497 |
| 8 | `impulse__ema3_dist` | 0.00638 | 0.0552 |
| 9 | `sequence_patterns__bullish_share_5` | 0.00392 | 0.0500 |
| 10 | `multi_timeframe__4h_price_vs_ema200` | 0.00341 | 0.0608 |
| 11 | `returns__cum_ret_50` | 0.00338 | 0.0537 |
| 12 | `prediction_proxy__ppx_uncertainty_12` | 0.00318 | 0.0576 |
| 13 | `ichimoku__cloud_thickness` | 0.00306 | 0.0420 |
| 14 | `impulse__wick_exhaustion_up` | 0.00297 | 0.0413 |
| 15 | `impulse__mom_atr_5` | 0.00263 | 0.0365 |
| 16 | `impulse__mom_atr_2` | 0.00257 | 0.0478 |
| 17 | `swing_position__swing_pos_120` | 0.00225 | 0.0449 |
| 18 | `impulse__vol_roc_3` | 0.00214 | 0.0893 |
| 19 | `trend__adx_14` | 0.00204 | 0.0396 |
| 20 | `regime__trend_strength_50` | 0.00105 | 0.0629 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_50` | 7.89 ⚠️ |
| `returns__cum_ret_50` | 7.07 ⚠️ |
| `impulse__ema3_dist` | 6.52 ⚠️ |
| `impulse__mom_atr_2` | 5.26 ⚠️ |
| `impulse__mom_atr_5` | 4.12 ✅ |
| `sequence_patterns__bullish_share_5` | 2.66 ✅ |
| `swing_position__swing_pos_120` | 2.59 ✅ |
| `volume__cmf_20` | 1.82 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.61 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.54 ✅ |
| `trend__adx_14` | 1.37 ✅ |
| `prediction_proxy__ppx_uncertainty_12` | 1.34 ✅ |
| `smart_money__ob_bear_dist` | 1.22 ✅ |
| `impulse__wick_exhaustion_up` | 1.20 ✅ |
| `smart_money__ob_bull_age` | 1.19 ✅ |
| `levels__dist_round_c` | 1.15 ✅ |
| `impulse__vol_roc_3` | 1.15 ✅ |
| `time__hours_to_friday_8utc` | 1.06 ✅ |
| `ichimoku__cloud_thickness` | 1.04 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04237, top_mi=0.0893, max_vif=7.89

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

![joint_levels_dist_round_c](plots/joint_levels_dist_round_c.png)

![joint_smart_money_ob_bull_age](plots/joint_smart_money_ob_bull_age.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
