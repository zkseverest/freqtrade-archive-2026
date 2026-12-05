# Feature Lab: t2_qtum_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.03957 | 0.0184 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01809 | 0.0028 |
| 3 | `ma_cross_context__adx_change_1` | 0.01598 | 0.0367 |
| 4 | `ma_geometry__bar_range` | 0.01450 | 0.0133 |
| 5 | `ma_geometry__dist_acc` | 0.00743 | 0.0084 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00588 | 0.0182 |
| 7 | `ma_cross_context__parkinson_20` | 0.00559 | 0.0279 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00536 | 0.0154 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00493 | 0.0038 |
| 10 | `ma_geometry__dist_z_50` | 0.00465 | 0.0000 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00442 | 0.0231 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00441 | 0.0034 |
| 13 | `ma_geometry__dist_min_20` | 0.00420 | 0.0149 |
| 14 | `ma_cross_context__dist_high_m1` | 0.00378 | 0.0262 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 6.34 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.64 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 3.91 ✅ |
| `ma_cross_context__pos_in_w2` | 3.14 ✅ |
| `ma_geometry__dist_z_50` | 2.99 ✅ |
| `ma_cross_context__cusum_net_s` | 2.04 ✅ |
| `ma_cross_context__vol_rank_200` | 2.02 ✅ |
| `ma_cross_context__dist_high_m1` | 1.93 ✅ |
| `ma_geometry__dist_min_20` | 1.68 ✅ |
| `ma_geometry__bar_range` | 1.46 ✅ |
| `ma_geometry__dist_acc` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.38 ✅ |
| `ma_cross_context__adx_change_1` | 1.33 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03957, top_mi=0.0367, max_vif=6.34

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
