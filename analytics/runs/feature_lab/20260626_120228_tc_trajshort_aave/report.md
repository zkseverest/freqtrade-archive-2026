# Feature Lab: tc_trajshort_aave

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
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
| 1 | `returns__cum_ret_50` | 0.03342 | 0.0632 |
| 2 | `strategy_metrics__calmar_168` | 0.02179 | 0.0484 |
| 3 | `prediction_proxy__ppx_uncertainty_48` | 0.01988 | 0.0683 |
| 4 | `regime__ret_skew_50` | 0.01673 | 0.0964 |
| 5 | `time__dom_sin` | 0.01480 | 0.0999 |
| 6 | `strategy_metrics__vov_24` | 0.01415 | 0.0928 |
| 7 | `regime__ret_kurt_50` | 0.01254 | 0.0490 |
| 8 | `volume__mfi_14` | 0.00950 | 0.0694 |
| 9 | `levels__dist_pmh` | 0.00856 | 0.0536 |
| 10 | `strategy_metrics__max_dd_168` | 0.00847 | 0.0977 |
| 11 | `trend__adx_28` | 0.00762 | 0.0884 |
| 12 | `returns__autocorr_1_50` | 0.00682 | 0.0517 |
| 13 | `strategy_metrics__cur_dd_168` | 0.00495 | 0.0474 |
| 14 | `strategy_metrics__max_dd_72` | 0.00301 | 0.0562 |
| 15 | `microstructure__true_range_rel` | 0.00295 | 0.0771 |
| 16 | `returns__logret_lag_3` | 0.00259 | 0.0757 |
| 17 | `strategy_metrics__ret_skew_72` | 0.00189 | 0.0809 |
| 18 | `volume__cmf_50` | 0.00104 | 0.0479 |
| 19 | `sequence_patterns__hl_count_5` | 0.00050 | 0.0507 |
| 20 | `regime__trend_strength_50` | 0.00044 | 0.0606 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__cum_ret_50` | 7.70 ⚠️ |
| `regime__trend_strength_50` | 7.51 ⚠️ |
| `strategy_metrics__cur_dd_168` | 6.49 ⚠️ |
| `strategy_metrics__max_dd_72` | 5.19 ⚠️ |
| `regime__ret_skew_50` | 3.51 ✅ |
| `strategy_metrics__ret_skew_72` | 3.30 ✅ |
| `strategy_metrics__max_dd_168` | 2.86 ✅ |
| `strategy_metrics__vov_24` | 2.38 ✅ |
| `strategy_metrics__calmar_168` | 2.31 ✅ |
| `volume__cmf_50` | 1.97 ✅ |
| `regime__ret_kurt_50` | 1.82 ✅ |
| `levels__dist_pmh` | 1.56 ✅ |
| `trend__adx_28` | 1.48 ✅ |
| `volume__mfi_14` | 1.47 ✅ |
| `microstructure__true_range_rel` | 1.36 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.32 ✅ |
| `sequence_patterns__hl_count_5` | 1.32 ✅ |
| `returns__logret_lag_3` | 1.29 ✅ |
| `returns__autocorr_1_50` | 1.17 ✅ |
| `time__dom_sin` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03342, top_mi=0.0999, max_vif=7.70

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

![joint_prediction_proxy_ppx_uncertainty_48](plots/joint_prediction_proxy_ppx_uncertainty_48.png)

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)

![joint_strategy_metrics_calmar_168](plots/joint_strategy_metrics_calmar_168.png)
