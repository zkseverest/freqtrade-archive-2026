# Feature Lab: tc_emaslope_ib_aave

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **304**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__kelly_24` | 0.02869 | 0.2909 |
| 2 | `macd_extended__macd_zscore_50` | 0.02302 | 0.3217 |
| 3 | `levels__dist_frac_h` | 0.02065 | 0.1982 |
| 4 | `trend__dmn_14` | 0.01523 | 0.2917 |
| 5 | `levels__dist_roll24l` | 0.01425 | 0.2794 |
| 6 | `trend__macd` | 0.01154 | 0.2656 |
| 7 | `strategy_metrics__cur_dd_72` | 0.01129 | 0.2457 |
| 8 | `strategy_metrics__kelly_72` | 0.00991 | 0.1936 |
| 9 | `strategy_metrics__cur_dd_24` | 0.00709 | 0.1950 |
| 10 | `smart_money__fvg_bear_resist_dist` | 0.00628 | 0.1631 |
| 11 | `momentum__stoch_k_21` | 0.00623 | 0.1695 |
| 12 | `ichimoku__price_to_cloud_top` | 0.00600 | 0.3056 |
| 13 | `volume__cmf_20` | 0.00596 | 0.1827 |
| 14 | `returns__cum_ret_50` | 0.00551 | 0.1899 |
| 15 | `swing_position__dist_to_low_120` | 0.00428 | 0.2475 |
| 16 | `smart_money__fvg_bull_count_50` | 0.00426 | 0.1578 |
| 17 | `strategy_metrics__profit_factor_24` | 0.00400 | 0.2429 |
| 18 | `strategy_metrics__calmar_24` | 0.00220 | 0.2796 |
| 19 | `levels__dist_roll120h` | 0.00216 | 0.2237 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__price_to_cloud_top` | 9.36 ⚠️ |
| `levels__dist_roll24l` | 7.38 ⚠️ |
| `trend__macd` | 6.99 ⚠️ |
| `momentum__stoch_k_21` | 6.89 ⚠️ |
| `strategy_metrics__cur_dd_72` | 6.47 ⚠️ |
| `macd_extended__macd_zscore_50` | 6.47 ⚠️ |
| `strategy_metrics__profit_factor_24` | 6.44 ⚠️ |
| `strategy_metrics__cur_dd_24` | 5.31 ⚠️ |
| `strategy_metrics__calmar_24` | 5.17 ⚠️ |
| `returns__cum_ret_50` | 5.11 ⚠️ |
| `strategy_metrics__kelly_24` | 4.88 ✅ |
| `trend__dmn_14` | 4.50 ✅ |
| `smart_money__fvg_bear_resist_dist` | 3.81 ✅ |
| `strategy_metrics__kelly_72` | 3.51 ✅ |
| `levels__dist_roll120h` | 2.84 ✅ |
| `volume__cmf_20` | 2.59 ✅ |
| `levels__dist_frac_h` | 2.51 ✅ |
| `smart_money__fvg_bull_count_50` | 2.05 ✅ |
| `swing_position__dist_to_low_120` | 1.87 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02869, top_mi=0.3217, max_vif=9.36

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

![joint_levels_dist_frac_h](plots/joint_levels_dist_frac_h.png)

![joint_macd_extended_macd_zscore_50](plots/joint_macd_extended_macd_zscore_50.png)

![joint_strategy_metrics_kelly_24](plots/joint_strategy_metrics_kelly_24.png)
