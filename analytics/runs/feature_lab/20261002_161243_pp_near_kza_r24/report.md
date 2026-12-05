# Feature Lab: pp_near_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__dist_curv_10` | 0.02061 | 0.0358 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01127 | 0.0354 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00997 | 0.0136 |
| 4 | `ma_geometry__lower_wick` | 0.00875 | 0.0317 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00843 | 0.0159 |
| 6 | `ma_cross_context__atr_change_10` | 0.00763 | 0.0084 |
| 7 | `ma_cross_context__squeeze_age` | 0.00331 | 0.0504 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00324 | 0.0428 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00272 | 0.0061 |
| 10 | `ma_geometry__approach_gap` | 0.00269 | 0.0372 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00260 | 0.0233 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00198 | 0.0357 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00197 | 0.0390 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00193 | 0.0154 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 6.06 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 5.16 ⚠️ |
| `ma_geometry__close_pos_in_bar` | 2.34 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.19 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.17 ✅ |
| `ma_cross_context__atr_change_10` | 1.95 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.95 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.85 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.82 ✅ |
| `ma_cross_context__vol_x_adx` | 1.46 ✅ |
| `ma_cross_context__squeeze_age` | 1.44 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02061, top_mi=0.0504, max_vif=6.06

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
