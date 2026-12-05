# Feature Lab: t4_op_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_s` | 0.03239 | 0.0017 |
| 2 | `ma_geometry__lower_wick` | 0.02201 | 0.0182 |
| 3 | `ma_cross_context__parkinson_20` | 0.01813 | 0.0112 |
| 4 | `ma_cross_context__range_w1` | 0.01197 | 0.0171 |
| 5 | `ma_cross_context__di_agree_dir` | 0.01145 | 0.0798 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.01065 | 0.0000 |
| 7 | `ma_cross_context__dist_low_w2` | 0.01012 | 0.0003 |
| 8 | `ma_cross_context__adx_change_1` | 0.00702 | 0.0544 |
| 9 | `ma_cross_context__adx_14` | 0.00641 | 0.0027 |
| 10 | `ma_geometry__n_cross_50` | 0.00503 | 0.0287 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00484 | 0.0300 |
| 12 | `ma_geometry__efficiency_20` | 0.00403 | 0.0000 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00288 | 0.0239 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00280 | 0.0584 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.95 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.37 ✅ |
| `ma_cross_context__range_w1` | 2.94 ✅ |
| `ma_cross_context__dist_low_w1` | 2.57 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.90 ✅ |
| `ma_cross_context__adx_change_1` | 1.65 ✅ |
| `ma_cross_context__adx_14` | 1.50 ✅ |
| `ma_cross_context__cusum_net_f` | 1.43 ✅ |
| `ma_geometry__efficiency_20` | 1.40 ✅ |
| `ma_cross_context__dist_low_w2` | 1.31 ✅ |
| `ma_geometry__lower_wick` | 1.27 ✅ |
| `ma_geometry__n_cross_50` | 1.25 ✅ |
| `ma_cross_context__di_agree_dir` | 1.19 ✅ |
| `ma_cross_context__parkinson_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03239, top_mi=0.0798, max_vif=4.95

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
