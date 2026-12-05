# Feature Lab: pp_bch_ch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01536 | 0.0232 |
| 2 | `ma_cross_context__vol_x_adx` | 0.00861 | 0.0160 |
| 3 | `ma_cross_context__atr_change_10` | 0.00740 | 0.0154 |
| 4 | `ma_geometry__bar_range` | 0.00728 | 0.0019 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00516 | 0.0139 |
| 6 | `ma_cross_context__pos_in_w1` | 0.00512 | 0.0115 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00477 | 0.0278 |
| 8 | `ma_geometry__dist_lag3` | 0.00424 | 0.0390 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00350 | 0.0171 |
| 10 | `ma_geometry__n_cross_100` | 0.00327 | 0.0055 |
| 11 | `ma_geometry__dist_std_20` | 0.00271 | 0.0000 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00269 | 0.0226 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00246 | 0.0032 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00231 | 0.0228 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 3.99 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.88 ✅ |
| `ma_cross_context__atr_change_10` | 2.16 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.05 ✅ |
| `ma_cross_context__vol_x_adx` | 1.73 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.66 ✅ |
| `ma_geometry__dist_lag3` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.53 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.52 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.36 ✅ |
| `ma_geometry__dist_std_20` | 1.29 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry__n_cross_100` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01536, top_mi=0.0390, max_vif=3.99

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
