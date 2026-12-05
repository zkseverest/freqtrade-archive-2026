# Feature Lab: t2_arpa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01431 | 0.0136 |
| 2 | `ma_geometry_ext__dist_reg_slope_10` | 0.00835 | 0.0375 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00658 | 0.0122 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00554 | 0.0331 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00531 | 0.0134 |
| 6 | `ma_geometry__prev_state_len` | 0.00480 | 0.0124 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00472 | 0.0268 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00455 | 0.0188 |
| 9 | `ma_geometry__dist_lag3` | 0.00451 | 0.0164 |
| 10 | `ma_cross_context__bb_width_20` | 0.00382 | 0.0107 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00361 | 0.0087 |
| 12 | `ma_cross_context__dist_high_w2` | 0.00302 | 0.0031 |
| 13 | `ma_geometry__px_vs_short_pct` | 0.00238 | 0.0264 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00231 | 0.0129 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.21 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 4.28 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.41 ✅ |
| `ma_geometry__px_vs_short_pct` | 3.03 ✅ |
| `ma_geometry__dist_lag3` | 2.80 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.04 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.84 ✅ |
| `ma_cross_context__dist_high_w1` | 1.83 ✅ |
| `ma_cross_context__vol_rank_200` | 1.77 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.70 ✅ |
| `ma_cross_context__dist_high_w2` | 1.70 ✅ |
| `ma_cross_context__bb_width_20` | 1.52 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.31 ✅ |
| `ma_geometry__prev_state_len` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01431, top_mi=0.0375, max_vif=5.21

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_dist_reg_slope_10](plots/joint_ma_geometry_ext_dist_reg_slope_10.png)
