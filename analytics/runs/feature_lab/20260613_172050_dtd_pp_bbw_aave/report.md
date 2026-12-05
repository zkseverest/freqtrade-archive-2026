# Feature Lab: dtd_pp_bbw_aave

**Target:** `bb_width_change` {'bb_period': 20, 'bb_std': 2.0, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_roll24l` | 0.48007 | 0.0852 |
| 2 | `momentum__cci_21` | 0.37964 | 0.3065 |
| 3 | `volatility__bb_width_20` | 0.31689 | 0.2753 |
| 4 | `momentum__roc_20` | 0.05584 | 0.2009 |
| 5 | `time__hours_to_friday_8utc` | 0.02647 | 0.1258 |
| 6 | `trend__macd` | 0.02318 | 0.1893 |
| 7 | `regime__choppiness_28` | 0.01733 | 0.1711 |
| 8 | `volume__obv` | 0.01398 | 0.0639 |
| 9 | `levels__dist_round_c` | 0.01155 | 0.0675 |
| 10 | `volume__eom_14` | 0.01073 | 0.0904 |
| 11 | `volatility__realized_vol_60` | 0.00988 | 0.0855 |
| 12 | `macd_extended__hist_energy_20` | 0.00877 | 0.0840 |
| 13 | `prediction_proxy__ppx_flip_rate_12` | 0.00794 | 0.1239 |
| 14 | `smart_money__ob_bear_age` | 0.00791 | 0.0919 |
| 15 | `strategy_metrics__ret_skew_24` | 0.00568 | 0.0799 |
| 16 | `regime__choppiness_14` | 0.00542 | 0.1180 |
| 17 | `volatility__bb_width_50` | 0.00518 | 0.1345 |
| 18 | `prediction_proxy__ppx_consensus_12` | 0.00356 | 0.1735 |
| 19 | `microstructure__vwap_dist_24` | 0.00310 | 0.1254 |
| 20 | `momentum__cci_14` | 0.00284 | 0.1651 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__roc_20` | 7.63 ⚠️ |
| `microstructure__vwap_dist_24` | 7.31 ⚠️ |
| `levels__dist_roll24l` | 4.90 ✅ |
| `volatility__bb_width_20` | 4.86 ✅ |
| `trend__macd` | 4.63 ✅ |
| `momentum__cci_21` | 4.04 ✅ |
| `prediction_proxy__ppx_consensus_12` | 3.75 ✅ |
| `regime__choppiness_28` | 3.60 ✅ |
| `momentum__cci_14` | 3.49 ✅ |
| `regime__choppiness_14` | 3.24 ✅ |
| `macd_extended__hist_energy_20` | 2.85 ✅ |
| `volatility__bb_width_50` | 2.85 ✅ |
| `volatility__realized_vol_60` | 2.64 ✅ |
| `volume__eom_14` | 2.31 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 1.70 ✅ |
| `volume__obv` | 1.29 ✅ |
| `strategy_metrics__ret_skew_24` | 1.25 ✅ |
| `smart_money__ob_bear_age` | 1.16 ✅ |
| `time__hours_to_friday_8utc` | 1.08 ✅ |
| `levels__dist_round_c` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.48007, top_mi=0.3065, max_vif=7.63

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

![joint_levels_dist_roll24l](plots/joint_levels_dist_roll24l.png)

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)
