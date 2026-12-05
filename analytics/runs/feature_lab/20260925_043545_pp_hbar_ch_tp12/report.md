# Feature Lab: pp_hbar_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.05237 | 0.0410 |
| 2 | `ma_cross_context__adx_change_1` | 0.03158 | 0.0385 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01439 | 0.0000 |
| 4 | `ma_cross_context__cusum_bars_since_f` | 0.00995 | 0.0024 |
| 5 | `ma_geometry__body_to_range` | 0.00993 | 0.0349 |
| 6 | `ma_geometry__dist` | 0.00886 | 0.0000 |
| 7 | `ma_geometry__dist_z_50` | 0.00792 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00570 | 0.0230 |
| 9 | `ma_geometry__slope_long_20` | 0.00538 | 0.0000 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00380 | 0.0236 |
| 11 | `ma_geometry__bar_range` | 0.00340 | 0.0000 |
| 12 | `ma_geometry__dist_lag1` | 0.00336 | 0.0012 |
| 13 | `ma_geometry__approach_gap` | 0.00331 | 0.0000 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00278 | 0.0181 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 4.50 ✅ |
| `ma_cross_context__adx_slope_5` | 3.75 ✅ |
| `ma_geometry__dist_lag1` | 2.32 ✅ |
| `ma_geometry__dist` | 2.23 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 2.12 ✅ |
| `ma_geometry__dist_z_50` | 2.12 ✅ |
| `ma_geometry__bar_range` | 1.80 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.77 ✅ |
| `ma_cross_context__bb_width_20` | 1.72 ✅ |
| `ma_geometry__slope_long_20` | 1.70 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.56 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.55 ✅ |
| `ma_geometry__body_to_range` | 1.38 ✅ |
| `ma_geometry__approach_gap` | 1.37 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05237, top_mi=0.0410, max_vif=4.50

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
