# Feature Lab: pp_iota_ch_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01792 | 0.0378 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01728 | 0.0279 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01581 | 0.0793 |
| 4 | `ma_cross_context__cusum_net_s` | 0.01300 | 0.0067 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.01126 | 0.0467 |
| 6 | `ma_geometry__slope_long_3` | 0.00897 | 0.0139 |
| 7 | `ma_cross_context__di_plus` | 0.00817 | 0.0611 |
| 8 | `ma_geometry__upper_wick` | 0.00790 | 0.0587 |
| 9 | `ma_cross_context__di_minus` | 0.00707 | 0.0419 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00697 | 0.0293 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00622 | 0.0577 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00608 | 0.0601 |
| 13 | `ma_geometry__efficiency_20` | 0.00578 | 0.0537 |
| 14 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00547 | 0.0657 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 3.63 ✅ |
| `ma_cross_context__di_plus` | 3.57 ✅ |
| `ma_cross_context__pos_in_w2` | 3.19 ✅ |
| `ma_geometry__slope_long_3` | 3.01 ✅ |
| `ma_cross_context__cusum_net_s` | 1.66 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.57 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.53 ✅ |
| `ma_geometry__efficiency_20` | 1.52 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.48 ✅ |
| `ma_geometry__upper_wick` | 1.41 ✅ |
| `ma_cross_context__vol_rank_200` | 1.38 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.26 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.26 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01792, top_mi=0.0793, max_vif=3.63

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
