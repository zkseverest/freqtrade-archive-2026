# Feature Lab: tc_trajshort_ib_sui

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_pml` | 0.10521 | 0.0589 |
| 2 | `time__dom_sin` | 0.09730 | 0.0745 |
| 3 | `time__hours_to_friday_8utc` | 0.07079 | 0.0468 |
| 4 | `volatility__atr_ratio_200` | 0.02601 | 0.0854 |
| 5 | `smart_money__fvg_bear_count_30` | 0.01676 | 0.0609 |
| 6 | `volatility__bb_width_50` | 0.01599 | 0.0351 |
| 7 | `volume__mfi_28` | 0.01593 | 0.0599 |
| 8 | `momentum__cci_21` | 0.01339 | 0.0456 |
| 9 | `ichimoku__tk_spread` | 0.01216 | 0.0428 |
| 10 | `strategy_metrics__tail_ratio_72` | 0.01181 | 0.0429 |
| 11 | `strategy_metrics__ret_kurt_168` | 0.01050 | 0.0668 |
| 12 | `volume__cmf_20` | 0.00928 | 0.0341 |
| 13 | `trend__adx_28` | 0.00871 | 0.0337 |
| 14 | `levels__dist_pwl` | 0.00759 | 0.0797 |
| 15 | `strategy_metrics__ret_skew_72` | 0.00400 | 0.0588 |
| 16 | `strategy_metrics__tail_ratio_24` | 0.00324 | 0.0338 |
| 17 | `levels__dist_round_c` | 0.00293 | 0.0516 |
| 18 | `levels__dist_pmh` | 0.00129 | 0.0608 |
| 19 | `time__month_sin` | 0.00006 | 0.0858 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume__mfi_28` | 2.85 ✅ |
| `volatility__bb_width_50` | 2.84 ✅ |
| `volatility__atr_ratio_200` | 2.80 ✅ |
| `levels__dist_pmh` | 2.53 ✅ |
| `strategy_metrics__tail_ratio_24` | 2.40 ✅ |
| `ichimoku__tk_spread` | 2.37 ✅ |
| `trend__adx_28` | 2.09 ✅ |
| `smart_money__fvg_bear_count_30` | 1.85 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.83 ✅ |
| `levels__dist_pml` | 1.77 ✅ |
| `levels__dist_pwl` | 1.67 ✅ |
| `volume__cmf_20` | 1.67 ✅ |
| `momentum__cci_21` | 1.54 ✅ |
| `time__month_sin` | 1.46 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.40 ✅ |
| `strategy_metrics__ret_skew_72` | 1.38 ✅ |
| `levels__dist_round_c` | 1.21 ✅ |
| `time__dom_sin` | 1.17 ✅ |
| `time__hours_to_friday_8utc` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.10521, top_mi=0.0858, max_vif=2.85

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

![joint_levels_dist_pml](plots/joint_levels_dist_pml.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)
