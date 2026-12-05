# Feature Lab: sol_ichi_meta_h24_cusum

**Target:** `ichimoku_meta_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20230101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **518**
- After quality filter: **512**
- After correlation prune: **420**
- After MI top-N: **50**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__ret_skew_50` | 0.00648 | 0.0417 |
| 2 | `strategy_metrics__vov_168` | 0.00510 | 0.0496 |
| 3 | `strategy_metrics__tail_ratio_168` | 0.00266 | 0.3295 |
| 4 | `strategy_metrics__max_dd_24` | 0.00246 | 0.2923 |
| 5 | `regime__ret_kurt_50` | 0.00237 | 0.0297 |
| 6 | `strategy_metrics__max_dd_168` | 0.00225 | 0.1477 |
| 7 | `volatility__realized_vol_60` | 0.00208 | 0.0541 |
| 8 | `time__month_cos` | 0.00150 | 0.0220 |
| 9 | `strategy_metrics__ret_skew_168` | 0.00146 | 0.0788 |
| 10 | `strategy_metrics__vov_72` | 0.00112 | 0.0309 |
| 11 | `time__dom_sin` | 0.00064 | 0.0282 |
| 12 | `strategy_metrics__max_dd_72` | 0.00029 | 0.2126 |
| 13 | `strategy_metrics__ret_kurt_72` | 0.00027 | 0.0407 |
| 14 | `strategy_metrics__ret_kurt_168` | 0.00021 | 0.0568 |
| 15 | `volatility__realized_vol_10` | 0.00013 | 0.0373 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__ret_kurt_72` | 5.03 ⚠️ |
| `volatility__realized_vol_60` | 3.97 ✅ |
| `regime__ret_kurt_50` | 3.74 ✅ |
| `strategy_metrics__max_dd_72` | 3.43 ✅ |
| `strategy_metrics__ret_kurt_168` | 2.49 ✅ |
| `strategy_metrics__max_dd_24` | 2.24 ✅ |
| `volatility__realized_vol_10` | 2.05 ✅ |
| `strategy_metrics__vov_72` | 2.03 ✅ |
| `strategy_metrics__max_dd_168` | 2.00 ✅ |
| `regime__ret_skew_50` | 1.75 ✅ |
| `strategy_metrics__ret_skew_168` | 1.64 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.55 ✅ |
| `strategy_metrics__vov_168` | 1.44 ✅ |
| `time__month_cos` | 1.20 ✅ |
| `time__dom_sin` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.00648, top_mi=0.3295, max_vif=5.03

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_strategy_metrics_tail_ratio_168](plots/joint_strategy_metrics_tail_ratio_168.png)

![joint_strategy_metrics_vov_168](plots/joint_strategy_metrics_vov_168.png)
