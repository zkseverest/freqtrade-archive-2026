# Feature Lab: pp_iota_fa_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__dist` | 0.00968 | 0.0000 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.00872 | 0.0508 |
| 3 | `ma_cross_context__natr_14` | 0.00627 | 0.0180 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00470 | 0.0104 |
| 5 | `ma_cross_context__pos_in_w2` | 0.00389 | 0.0158 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.00375 | 0.0160 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00321 | 0.0553 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00311 | 0.0192 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00293 | 0.0485 |
| 10 | `ma_geometry__dist_z_50` | 0.00226 | 0.0071 |
| 11 | `ma_geometry__slope_short_streak` | 0.00220 | 0.0100 |
| 12 | `ma_geometry__bar_above_long` | 0.00210 | 0.0000 |
| 13 | `ma_geometry__dist_lag5` | 0.00167 | 0.0131 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00166 | 0.0019 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 4.22 ✅ |
| `ma_geometry__dist_lag5` | 4.16 ✅ |
| `ma_geometry__bar_above_long` | 3.55 ✅ |
| `ma_geometry__dist` | 3.46 ✅ |
| `ma_geometry__dist_z_50` | 3.42 ✅ |
| `ma_cross_context__pos_in_w2` | 2.99 ✅ |
| `ma_geometry__slope_short_streak` | 2.88 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.91 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.79 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.31 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.14 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.11 ✅ |
| `ma_cross_context__natr_14` | 1.10 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00968, top_mi=0.0553, max_vif=4.22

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)
