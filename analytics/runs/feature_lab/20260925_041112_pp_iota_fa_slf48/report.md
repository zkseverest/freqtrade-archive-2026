# Feature Lab: pp_iota_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.00875 | 0.0189 |
| 2 | `ma_geometry__upper_wick` | 0.00710 | 0.0271 |
| 3 | `ma_geometry__bar_range` | 0.00648 | 0.0000 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00515 | 0.0154 |
| 5 | `ma_geometry_ext__px_vs_mid` | 0.00501 | 0.0000 |
| 6 | `ma_geometry__n_cross_50` | 0.00500 | 0.0204 |
| 7 | `ma_geometry__dist` | 0.00379 | 0.0200 |
| 8 | `ma_geometry__approach_gap` | 0.00315 | 0.0014 |
| 9 | `ma_geometry__lower_wick` | 0.00280 | 0.0000 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00251 | 0.0024 |
| 11 | `ma_geometry__body` | 0.00242 | 0.0000 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00164 | 0.0344 |
| 13 | `ma_geometry_ext__dist_reg_r2_10` | 0.00135 | 0.0005 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00127 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.39 ⚠️ |
| `ma_geometry__dist` | 3.33 ✅ |
| `ma_geometry__body` | 2.30 ✅ |
| `ma_cross_context__pos_in_w1` | 1.66 ✅ |
| `ma_geometry__bar_range` | 1.59 ✅ |
| `ma_geometry__lower_wick` | 1.39 ✅ |
| `ma_cross_context__adx_rank_200` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.14 ✅ |
| `ma_geometry__n_cross_50` | 1.10 ✅ |
| `ma_cross_context__vol_rank_200` | 1.09 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.07 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00875, top_mi=0.0344, max_vif=5.39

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
