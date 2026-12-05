# Feature Lab: t3_btc_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02845 | 0.0404 |
| 2 | `ma_cross_context__vol_rank_200` | 0.02207 | 0.0205 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01724 | 0.0289 |
| 4 | `ma_cross_context__vol_x_adx` | 0.01338 | 0.0300 |
| 5 | `ma_cross_context__bars_since_low_w1` | 0.01182 | 0.0489 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.01131 | 0.0301 |
| 7 | `ma_cross_context__adx_14` | 0.01097 | 0.0279 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00922 | 0.0427 |
| 9 | `ma_cross_context__di_plus` | 0.00743 | 0.0093 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00606 | 0.0121 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00460 | 0.0066 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00437 | 0.0374 |
| 13 | `ma_geometry_ext__atr_vs_dist` | 0.00417 | 0.0076 |
| 14 | `ma_geometry__dist_z_50` | 0.00274 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 4.19 ✅ |
| `ma_cross_context__adx_14` | 2.90 ✅ |
| `ma_cross_context__vol_rank_200` | 2.51 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.11 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.85 ✅ |
| `ma_geometry__dist_z_50` | 1.80 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.68 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_cross_context__di_plus` | 1.34 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.32 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.05 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02845, top_mi=0.0489, max_vif=4.19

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
