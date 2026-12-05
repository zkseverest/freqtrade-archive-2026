# Feature Lab: pp_hbar_ch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_geometry__prev_state_len` | 0.03412 | 0.0288 |
| 2 | `ma_geometry__body_to_range` | 0.02470 | 0.0000 |
| 3 | `ma_cross_context__bb_width_20` | 0.01937 | 0.0446 |
| 4 | `ma_geometry__body` | 0.01503 | 0.0000 |
| 5 | `ma_cross_context__adx_change_1` | 0.00949 | 0.0017 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.00813 | 0.0014 |
| 7 | `ma_geometry__slope_long_10` | 0.00671 | 0.0479 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00521 | 0.0805 |
| 9 | `ma_cross_context__dist_high_m1` | 0.00489 | 0.0339 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00373 | 0.0449 |
| 11 | `ma_cross_context__cusum_last_sign_s` | 0.00366 | 0.0013 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00312 | 0.0102 |
| 13 | `ma_cross_context__squeeze_age` | 0.00269 | 0.0208 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00266 | 0.0494 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.12 ✅ |
| `ma_cross_context__adx_rank_200` | 2.74 ✅ |
| `ma_geometry__slope_long_10` | 2.44 ✅ |
| `ma_cross_context__pos_in_m1` | 2.17 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 2.11 ✅ |
| `ma_cross_context__dist_high_m1` | 2.06 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.68 ✅ |
| `ma_cross_context__bb_width_20` | 1.60 ✅ |
| `ma_geometry__prev_state_len` | 1.52 ✅ |
| `ma_geometry__body` | 1.48 ✅ |
| `ma_cross_context__adx_change_1` | 1.34 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.25 ✅ |
| `ma_cross_context__squeeze_age` | 1.23 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03412, top_mi=0.0805, max_vif=3.12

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
