# Feature Lab: t3_xlm_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.05522 | 0.0210 |
| 2 | `ma_geometry__efficiency_20` | 0.01668 | 0.0000 |
| 3 | `ma_geometry__body_to_range` | 0.01193 | 0.0278 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00999 | 0.0215 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00951 | 0.0174 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00894 | 0.0043 |
| 7 | `ma_cross_context__bb_width_20` | 0.00872 | 0.0086 |
| 8 | `ma_cross_context__di_ratio` | 0.00639 | 0.0105 |
| 9 | `ma_geometry__dist_std_20` | 0.00622 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00389 | 0.0301 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00364 | 0.0189 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00301 | 0.0172 |
| 13 | `ma_cross_context__squeeze_age` | 0.00243 | 0.0646 |
| 14 | `ma_geometry__upper_wick` | 0.00242 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.11 ✅ |
| `ma_cross_context__vol_rank_200` | 2.49 ✅ |
| `ma_cross_context__di_ratio` | 1.81 ✅ |
| `ma_cross_context__pos_in_w2` | 1.61 ✅ |
| `ma_cross_context__bb_width_20` | 1.59 ✅ |
| `ma_geometry__dist_std_20` | 1.58 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.45 ✅ |
| `ma_geometry__efficiency_20` | 1.42 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.39 ✅ |
| `ma_cross_context__squeeze_age` | 1.38 ✅ |
| `ma_geometry__upper_wick` | 1.36 ✅ |
| `ma_geometry__body_to_range` | 1.26 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.25 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05522, top_mi=0.0646, max_vif=3.11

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
