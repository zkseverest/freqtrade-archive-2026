# Feature Lab: pp_iota_ch_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01993 | 0.0171 |
| 2 | `ma_geometry__body` | 0.01255 | 0.0273 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.01139 | 0.0141 |
| 4 | `ma_cross_context__adx_change_1` | 0.01086 | 0.0158 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.01016 | 0.0000 |
| 6 | `ma_cross_context__adx_14` | 0.00975 | 0.0098 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00507 | 0.0131 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00426 | 0.0540 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00314 | 0.0083 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00294 | 0.0015 |
| 11 | `ma_geometry__dist` | 0.00240 | 0.0000 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00225 | 0.0208 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00222 | 0.0205 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00218 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 3.29 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 3.11 ✅ |
| `ma_geometry__body` | 2.39 ✅ |
| `ma_geometry__dist` | 2.20 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.08 ✅ |
| `ma_cross_context__dist_low_w2` | 1.66 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.54 ✅ |
| `ma_cross_context__adx_14` | 1.49 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.40 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.31 ✅ |
| `ma_cross_context__adx_change_1` | 1.24 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.12 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01993, top_mi=0.0540, max_vif=3.29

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
