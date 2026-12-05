# Feature Lab: pp_band_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01630 | 0.0015 |
| 2 | `ma_geometry_ext__mid_vs_long` | 0.01370 | 0.0062 |
| 3 | `ma_geometry_ext__slope_short_std_20` | 0.00993 | 0.0328 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00634 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.00437 | 0.0164 |
| 6 | `ma_geometry__dist_pct_rank_200` | 0.00385 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00323 | 0.0113 |
| 8 | `ma_cross_context__natr_14` | 0.00294 | 0.0125 |
| 9 | `ma_geometry__slope_short_10` | 0.00197 | 0.0055 |
| 10 | `ma_geometry__slope_agree` | 0.00171 | 0.0000 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00168 | 0.0068 |
| 12 | `ma_geometry__slope_long_20` | 0.00116 | 0.0000 |
| 13 | `ma_geometry__body` | 0.00109 | 0.0000 |
| 14 | `ma_geometry__dist_z_50` | 0.00097 | 0.0242 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 6.81 ⚠️ |
| `ma_cross_context__natr_14` | 6.37 ⚠️ |
| `ma_geometry__slope_long_20` | 2.88 ✅ |
| `ma_geometry__dist_z_50` | 2.30 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.21 ✅ |
| `ma_cross_context__dist_low_w2` | 1.81 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.71 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.54 ✅ |
| `ma_geometry__slope_short_10` | 1.52 ✅ |
| `ma_geometry__body` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.18 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |
| `ma_geometry__slope_agree` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01630, top_mi=0.0328, max_vif=6.81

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

![joint_ma_geometry_ext_mid_vs_long](plots/joint_ma_geometry_ext_mid_vs_long.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
