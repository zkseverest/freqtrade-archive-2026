# Feature Lab: fn_ATOM_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.08622 | 0.0155 |
| 2 | `ma_cross_context__dist_low_w2` | 0.02458 | 0.0134 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01874 | 0.0276 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.01275 | 0.0083 |
| 5 | `ma_cross_context__cusum_dir_agree` | 0.01206 | 0.0099 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.01174 | 0.0254 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00703 | 0.0000 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00607 | 0.0021 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00380 | 0.0437 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00348 | 0.0230 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00318 | 0.0096 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00309 | 0.0550 |
| 13 | `ma_geometry__dist` | 0.00301 | 0.0041 |
| 14 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00282 | 0.0155 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w2` | 3.03 ✅ |
| `ma_cross_context__vol_rank_200` | 2.88 ✅ |
| `ma_cross_context__dist_low_w1` | 2.49 ✅ |
| `ma_cross_context__pos_in_w2` | 2.45 ✅ |
| `ma_cross_context__vol_x_adx` | 2.20 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.80 ✅ |
| `ma_geometry__dist` | 1.69 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.43 ✅ |
| `ma_cross_context__adx_slope_5` | 1.33 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.14 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.08622, top_mi=0.0550, max_vif=3.03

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
