# Feature Lab: dt_pp_sharpe_sui

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_low_48` | 0.02223 | 0.0558 |
| 2 | `swing_position__dist_to_low_120` | 0.02024 | 0.0510 |
| 3 | `time__dom_cos` | 0.01913 | 0.0525 |
| 4 | `ichimoku__chikou_vs_cloud_bot_26` | 0.01419 | 0.0633 |
| 5 | `sequence_patterns__range_expansion_10_50` | 0.01386 | 0.0746 |
| 6 | `trend__adx_28` | 0.01044 | 0.0427 |
| 7 | `smart_money__eqh_count_50` | 0.00986 | 0.0539 |
| 8 | `prediction_proxy__ppx_flip_rate_48` | 0.00681 | 0.0665 |
| 9 | `smart_money__fvg_bull_count_50` | 0.00660 | 0.0469 |
| 10 | `regime__choppiness_28` | 0.00599 | 0.0744 |
| 11 | `sequence_patterns__inside_bar_density_10` | 0.00500 | 0.0811 |
| 12 | `multi_timeframe__4h_price_vs_ema200` | 0.00405 | 0.0431 |
| 13 | `macd_extended__macd_zscore_50` | 0.00380 | 0.0540 |
| 14 | `volume__cmf_20` | 0.00231 | 0.0434 |
| 15 | `sequence_patterns__outside_bar_density_20` | 0.00167 | 0.0670 |
| 16 | `regime__ret_skew_50` | 0.00092 | 0.0553 |
| 17 | `returns__ret_lag_13` | 0.00034 | 0.0479 |
| 18 | `sequence_patterns__inside_bar_density_20` | 0.00022 | 0.0572 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__chikou_vs_cloud_bot_26` | 4.72 ✅ |
| `macd_extended__macd_zscore_50` | 3.17 ✅ |
| `swing_position__dist_to_low_120` | 2.53 ✅ |
| `swing_position__dist_to_low_48` | 2.25 ✅ |
| `sequence_patterns__inside_bar_density_20` | 2.04 ✅ |
| `smart_money__fvg_bull_count_50` | 2.03 ✅ |
| `sequence_patterns__inside_bar_density_10` | 2.02 ✅ |
| `volume__cmf_20` | 1.54 ✅ |
| `regime__choppiness_28` | 1.53 ✅ |
| `trend__adx_28` | 1.48 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.45 ✅ |
| `regime__ret_skew_50` | 1.43 ✅ |
| `prediction_proxy__ppx_flip_rate_48` | 1.37 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.35 ✅ |
| `returns__ret_lag_13` | 1.12 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.08 ✅ |
| `smart_money__eqh_count_50` | 1.05 ✅ |
| `time__dom_cos` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02223, top_mi=0.0811, max_vif=4.72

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

![joint_swing_position_dist_to_low_120](plots/joint_swing_position_dist_to_low_120.png)

![joint_swing_position_dist_to_low_48](plots/joint_swing_position_dist_to_low_48.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)
