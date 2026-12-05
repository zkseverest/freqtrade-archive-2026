# Feature Lab: fn_XLM_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'ema'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.01470 | 0.0793 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01173 | 0.0534 |
| 3 | `ma_cross_context__gap_high_w1_m1` | 0.01003 | 0.0093 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00878 | 0.0010 |
| 5 | `ma_geometry__efficiency_20` | 0.00862 | 0.0065 |
| 6 | `ma_geometry__n_cross_50` | 0.00676 | 0.0000 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00490 | 0.0561 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00458 | 0.0222 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00336 | 0.0205 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00268 | 0.0245 |
| 11 | `ma_cross_context__adx_change_1` | 0.00186 | 0.0043 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00163 | 0.0008 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00147 | 0.0228 |
| 14 | `ma_geometry__n_cross_100` | 0.00126 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 7.47 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 3.92 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.25 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.69 ✅ |
| `ma_cross_context__vol_rank_200` | 2.29 ✅ |
| `ma_geometry__n_cross_50` | 2.22 ✅ |
| `ma_geometry__n_cross_100` | 2.13 ✅ |
| `ma_cross_context__vol_x_adx` | 2.13 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.12 ✅ |
| `ma_geometry__efficiency_20` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.29 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.29 ✅ |
| `ma_cross_context__adx_change_1` | 1.28 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01470, top_mi=0.0793, max_vif=7.47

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
