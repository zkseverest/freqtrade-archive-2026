# Feature Lab: t2_arpa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.01552 | 0.0353 |
| 2 | `ma_geometry__upper_wick` | 0.00812 | 0.0199 |
| 3 | `ma_geometry_ext__curv_short_5` | 0.00541 | 0.0253 |
| 4 | `ma_cross_context__dist_high_w1` | 0.00523 | 0.0330 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00522 | 0.0220 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00506 | 0.0000 |
| 7 | `ma_geometry__dist_std_20` | 0.00500 | 0.0034 |
| 8 | `ma_geometry__dist_lag3` | 0.00491 | 0.0332 |
| 9 | `ma_geometry_ext__mid_vs_long` | 0.00407 | 0.0333 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00296 | 0.0064 |
| 11 | `ma_geometry__n_cross_100` | 0.00259 | 0.0027 |
| 12 | `ma_geometry_ext__dist_reg_slope_10` | 0.00254 | 0.0412 |
| 13 | `ma_geometry__slope_short_streak` | 0.00204 | 0.0336 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 5.40 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.05 ✅ |
| `ma_geometry_ext__mid_vs_long` | 4.02 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.86 ✅ |
| `ma_geometry__slope_short_streak` | 2.66 ✅ |
| `ma_cross_context__dist_high_w1` | 1.69 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.66 ✅ |
| `ma_cross_context__dist_low_w1` | 1.60 ✅ |
| `ma_geometry__dist_std_20` | 1.39 ✅ |
| `ma_geometry__upper_wick` | 1.19 ✅ |
| `ma_cross_context__vol_rank_200` | 1.07 ✅ |
| `ma_geometry__n_cross_100` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01552, top_mi=0.0412, max_vif=5.40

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

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
