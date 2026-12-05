# Feature Lab: fn_XMR_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.00993 | 0.0129 |
| 2 | `ma_cross_context__cusum_rate_96` | 0.00892 | 0.0071 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00854 | 0.0043 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00752 | 0.0052 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00693 | 0.0142 |
| 6 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00600 | 0.0120 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00578 | 0.0065 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00527 | 0.0075 |
| 9 | `ma_geometry__dist_std_20` | 0.00427 | 0.0177 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00314 | 0.0457 |
| 11 | `ma_geometry__dist_acc` | 0.00313 | 0.0000 |
| 12 | `ma_geometry__body` | 0.00304 | 0.0000 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00221 | 0.0051 |
| 14 | `ma_geometry__dist_z_50` | 0.00211 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.65 ✅ |
| `ma_geometry__body` | 2.33 ✅ |
| `ma_cross_context__vol_x_adx` | 2.30 ✅ |
| `ma_geometry__dist_acc` | 2.13 ✅ |
| `ma_geometry__dist_z_50` | 2.11 ✅ |
| `ma_cross_context__dist_low_w2` | 1.88 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.77 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.75 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.56 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.51 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.39 ✅ |
| `ma_geometry__dist_std_20` | 1.23 ✅ |
| `ma_cross_context__adx_slope_5` | 1.22 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00993, top_mi=0.0457, max_vif=2.65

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
