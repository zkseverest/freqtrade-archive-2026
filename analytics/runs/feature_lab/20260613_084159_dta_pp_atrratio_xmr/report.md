# Feature Lab: dta_pp_atrratio_xmr

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__atr_ratio_200` | 0.09981 | 0.1001 |
| 2 | `divergence__div_corr_rsi14_20` | 0.01901 | 0.0525 |
| 3 | `impulse__rv_ratio_5_20` | 0.01423 | 0.0476 |
| 4 | `volatility__bb_width_20` | 0.01386 | 0.1555 |
| 5 | `levels__dist_frac_l` | 0.01333 | 0.0790 |
| 6 | `multi_timeframe__1d_trend` | 0.00946 | 0.0588 |
| 7 | `levels__dist_pmh` | 0.00924 | 0.0945 |
| 8 | `time__hour_cos` | 0.00812 | 0.0597 |
| 9 | `levels__dist_pml` | 0.00755 | 0.0566 |
| 10 | `time__hours_to_friday_8utc` | 0.00691 | 0.0751 |
| 11 | `momentum__cci_21` | 0.00649 | 0.0461 |
| 12 | `multi_timeframe__1d_atr_pct` | 0.00489 | 0.0838 |
| 13 | `volume__cmf_50` | 0.00427 | 0.0520 |
| 14 | `strategy_metrics__tail_ratio_72` | 0.00355 | 0.0582 |
| 15 | `regime__vol_regime` | 0.00343 | 0.0696 |
| 16 | `levels__dist_roll24l` | 0.00303 | 0.0704 |
| 17 | `sequence_patterns__dir_signature_4` | 0.00292 | 0.0479 |
| 18 | `prediction_proxy__ppx_consensus_48` | 0.00266 | 0.0760 |
| 19 | `strategy_metrics__cur_dd_168` | 0.00256 | 0.0693 |
| 20 | `strategy_metrics__ret_skew_168` | 0.00254 | 0.0996 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 5.73 ⚠️ |
| `volatility__bb_width_20` | 5.20 ⚠️ |
| `multi_timeframe__1d_trend` | 4.22 ✅ |
| `levels__dist_pml` | 3.80 ✅ |
| `levels__dist_pmh` | 2.83 ✅ |
| `strategy_metrics__cur_dd_168` | 2.60 ✅ |
| `prediction_proxy__ppx_consensus_48` | 2.48 ✅ |
| `regime__vol_regime` | 2.30 ✅ |
| `momentum__cci_21` | 2.25 ✅ |
| `levels__dist_roll24l` | 2.24 ✅ |
| `volume__cmf_50` | 2.13 ✅ |
| `levels__dist_frac_l` | 2.08 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.86 ✅ |
| `strategy_metrics__ret_skew_168` | 1.62 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.46 ✅ |
| `impulse__rv_ratio_5_20` | 1.32 ✅ |
| `divergence__div_corr_rsi14_20` | 1.26 ✅ |
| `time__hour_cos` | 1.13 ✅ |
| `sequence_patterns__dir_signature_4` | 1.09 ✅ |
| `time__hours_to_friday_8utc` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.09981, top_mi=0.1555, max_vif=5.73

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

![joint_divergence_div_corr_rsi14_20](plots/joint_divergence_div_corr_rsi14_20.png)

![joint_impulse_rv_ratio_5_20](plots/joint_impulse_rv_ratio_5_20.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
