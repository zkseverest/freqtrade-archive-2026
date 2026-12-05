# Feature Lab: pp_bch_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__range_m1_over_w1` | 0.02466 | 0.0155 |
| 2 | `ma_cross_context__bb_width_20` | 0.01927 | 0.0181 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01905 | 0.0325 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00618 | 0.0053 |
| 5 | `ma_geometry_ext__dist_reg_slope_10` | 0.00565 | 0.0384 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00393 | 0.0000 |
| 7 | `ma_geometry__n_cross_100` | 0.00333 | 0.0000 |
| 8 | `ma_geometry__lower_wick` | 0.00269 | 0.0195 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00262 | 0.0179 |
| 10 | `ma_geometry__prev_state_len` | 0.00246 | 0.0000 |
| 11 | `ma_geometry__slope_short_10` | 0.00237 | 0.0375 |
| 12 | `ma_geometry__dist_max_20` | 0.00219 | 0.0000 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00202 | 0.0064 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00164 | 0.0089 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.41 ✅ |
| `ma_cross_context__vol_rank_200` | 3.16 ✅ |
| `ma_cross_context__vol_x_adx` | 2.79 ✅ |
| `ma_cross_context__bb_width_20` | 2.32 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.28 ✅ |
| `ma_geometry__dist_max_20` | 2.09 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.51 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.40 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.36 ✅ |
| `ma_geometry__slope_short_10` | 1.25 ✅ |
| `ma_geometry__prev_state_len` | 1.23 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |
| `ma_geometry__lower_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02466, top_mi=0.0384, max_vif=3.41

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)
