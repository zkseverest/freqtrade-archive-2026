# Feature Lab: tc_emaslope_eth

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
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
| 1 | `multi_timeframe__1d_atr_pct` | 0.06977 | 0.1688 |
| 2 | `momentum__rsi_21` | 0.03871 | 0.2245 |
| 3 | `strategy_metrics__cur_dd_168` | 0.02146 | 0.1936 |
| 4 | `strategy_metrics__tail_ratio_72` | 0.01883 | 0.1752 |
| 5 | `levels__dist_frac_l` | 0.01693 | 0.1592 |
| 6 | `microstructure__cvd_change_50` | 0.01330 | 0.1873 |
| 7 | `strategy_metrics__max_dd_72` | 0.01180 | 0.1765 |
| 8 | `strategy_metrics__tail_ratio_168` | 0.01066 | 0.1645 |
| 9 | `swing_position__swing_pos_120` | 0.01014 | 0.2014 |
| 10 | `swing_position__swing_pos_48` | 0.00867 | 0.1901 |
| 11 | `ichimoku__price_to_cloud_bot` | 0.00827 | 0.2143 |
| 12 | `smart_money__fvg_bear_resist_dist` | 0.00710 | 0.1881 |
| 13 | `trend__macd` | 0.00670 | 0.2801 |
| 14 | `volume__obv_change_50` | 0.00606 | 0.1874 |
| 15 | `strategy_metrics__calmar_168` | 0.00495 | 0.1566 |
| 16 | `strategy_metrics__win_rate_24` | 0.00487 | 0.1611 |
| 17 | `smart_money__eql_dist_50` | 0.00467 | 0.1977 |
| 18 | `levels__dist_roll120h` | 0.00342 | 0.1587 |
| 19 | `multi_timeframe__4h_rsi_14` | 0.00340 | 0.2631 |
| 20 | `strategy_metrics__ret_kurt_72` | 0.00336 | 0.1619 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_21` | 7.45 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 6.19 ⚠️ |
| `swing_position__swing_pos_48` | 6.15 ⚠️ |
| `swing_position__swing_pos_120` | 6.02 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 5.12 ⚠️ |
| `trend__macd` | 5.04 ⚠️ |
| `microstructure__cvd_change_50` | 3.42 ✅ |
| `smart_money__eql_dist_50` | 2.82 ✅ |
| `strategy_metrics__cur_dd_168` | 2.77 ✅ |
| `smart_money__fvg_bear_resist_dist` | 2.60 ✅ |
| `levels__dist_roll120h` | 2.25 ✅ |
| `strategy_metrics__max_dd_72` | 1.96 ✅ |
| `strategy_metrics__calmar_168` | 1.88 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.87 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.86 ✅ |
| `levels__dist_frac_l` | 1.66 ✅ |
| `volume__obv_change_50` | 1.66 ✅ |
| `strategy_metrics__win_rate_24` | 1.63 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.20 ✅ |
| `strategy_metrics__ret_kurt_72` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.06977, top_mi=0.2801, max_vif=7.45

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

![joint_momentum_rsi_21](plots/joint_momentum_rsi_21.png)

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_strategy_metrics_cur_dd_168](plots/joint_strategy_metrics_cur_dd_168.png)
