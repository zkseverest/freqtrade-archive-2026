# Feature Lab: pp_hbar_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_m1` | 0.03286 | 0.0182 |
| 2 | `ma_geometry__body` | 0.01668 | 0.0000 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01541 | 0.0009 |
| 4 | `ma_geometry__body_to_range` | 0.01311 | 0.0000 |
| 5 | `ma_cross_context__adx_rank_200` | 0.00987 | 0.0231 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00853 | 0.0000 |
| 7 | `ma_cross_context__adx_change_1` | 0.00682 | 0.0000 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00503 | 0.0307 |
| 9 | `ma_geometry__dist_min_20` | 0.00365 | 0.0739 |
| 10 | `ma_geometry__dist_lag5` | 0.00340 | 0.0000 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00282 | 0.0042 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00188 | 0.0407 |
| 13 | `ma_geometry__n_cross_50` | 0.00118 | 0.0000 |
| 14 | `ma_cross_context__expansion_age` | 0.00091 | 0.0093 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 8.01 ⚠️ |
| `ma_geometry__dist_min_20` | 5.40 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.32 ✅ |
| `ma_cross_context__vol_x_adx` | 3.05 ✅ |
| `ma_cross_context__adx_rank_200` | 2.90 ✅ |
| `ma_geometry__body` | 2.15 ✅ |
| `ma_cross_context__cusum_net_s` | 1.82 ✅ |
| `ma_geometry__n_cross_50` | 1.75 ✅ |
| `ma_cross_context__pos_in_m1` | 1.70 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.62 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.61 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_cross_context__expansion_age` | 1.40 ✅ |
| `ma_geometry__body_to_range` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03286, top_mi=0.0739, max_vif=8.01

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
