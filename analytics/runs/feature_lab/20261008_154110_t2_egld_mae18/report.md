# Feature Lab: t2_egld_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.02034 | 0.0297 |
| 2 | `ma_cross_context__bb_width_20` | 0.01692 | 0.0541 |
| 3 | `ma_cross_context__di_plus` | 0.01126 | 0.0217 |
| 4 | `ma_cross_context__parkinson_20` | 0.01057 | 0.0300 |
| 5 | `ma_geometry_ext__ma_long_env_pos` | 0.00933 | 0.0064 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00852 | 0.0532 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00723 | 0.0233 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00634 | 0.0279 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00600 | 0.0352 |
| 10 | `ma_geometry__dist_lag5` | 0.00548 | 0.0403 |
| 11 | `ma_geometry__body` | 0.00547 | 0.0000 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00539 | 0.0244 |
| 13 | `ma_cross_context__adx_14` | 0.00474 | 0.0214 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00395 | 0.0186 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 5.21 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.63 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.46 ✅ |
| `ma_cross_context__parkinson_20` | 3.96 ✅ |
| `ma_cross_context__di_plus` | 2.80 ✅ |
| `ma_geometry__dist_lag5` | 2.70 ✅ |
| `ma_geometry__body` | 2.35 ✅ |
| `ma_cross_context__pos_in_w2` | 1.70 ✅ |
| `ma_cross_context__dist_high_w1` | 1.69 ✅ |
| `ma_geometry__bar_range` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.33 ✅ |
| `ma_cross_context__adx_14` | 1.28 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.28 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02034, top_mi=0.0541, max_vif=5.21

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
