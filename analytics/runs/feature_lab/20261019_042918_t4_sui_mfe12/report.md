# Feature Lab: t4_sui_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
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
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.01575 | 0.0000 |
| 2 | `ma_geometry__n_cross_50` | 0.01276 | 0.0000 |
| 3 | `ma_geometry__bar_range` | 0.01030 | 0.0082 |
| 4 | `ma_cross_context__bb_width_20` | 0.00934 | 0.0481 |
| 5 | `ma_cross_context__pos_in_w2` | 0.00805 | 0.0252 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00713 | 0.0846 |
| 7 | `ma_geometry_ext__short_vs_mid` | 0.00651 | 0.0005 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00536 | 0.0039 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00485 | 0.0397 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00404 | 0.1132 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00388 | 0.0418 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00332 | 0.0131 |
| 13 | `ma_cross_context__parkinson_20` | 0.00179 | 0.0000 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00175 | 0.0076 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.97 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.45 ✅ |
| `ma_cross_context__dist_high_w2` | 3.06 ✅ |
| `ma_cross_context__parkinson_20` | 2.76 ✅ |
| `ma_cross_context__pos_in_w2` | 2.20 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.89 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.53 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.44 ✅ |
| `ma_geometry_ext__short_vs_mid` | 1.39 ✅ |
| `ma_geometry__n_cross_50` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.31 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.17 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01575, top_mi=0.1132, max_vif=4.97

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_n_cross_50](plots/joint_ma_geometry_n_cross_50.png)
