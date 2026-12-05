# Feature Lab: fn3_BTC_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 40, 'kind': 'sma', 'tp_mult': 6.0}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03025 | 0.0331 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01156 | 0.0009 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.00812 | 0.0087 |
| 4 | `ma_cross_context__bb_width_20` | 0.00503 | 0.0479 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.00408 | 0.0126 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00400 | 0.0217 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00282 | 0.0351 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00188 | 0.0144 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00173 | 0.0150 |
| 10 | `ma_cross_context__adx_28` | 0.00163 | 0.0475 |
| 11 | `ma_geometry__dist` | 0.00090 | 0.0000 |
| 12 | `ma_cross_context__cusum_dir_agree` | 0.00081 | 0.0049 |
| 13 | `ma_geometry__dist_lag5` | 0.00076 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00055 | 0.0209 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_28` | 4.24 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.84 ✅ |
| `ma_geometry__dist_lag5` | 2.43 ✅ |
| `ma_geometry__dist` | 2.36 ✅ |
| `ma_cross_context__vol_rank_200` | 2.10 ✅ |
| `ma_cross_context__adx_fast_slow` | 2.05 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.99 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.99 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.96 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.95 ✅ |
| `ma_cross_context__bb_width_20` | 1.62 ✅ |
| `ma_cross_context__cusum_net_s` | 1.35 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.18 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03025, top_mi=0.0479, max_vif=4.24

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

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
