# Feature Lab: pp_iota_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.01068 | 0.1898 |
| 2 | `ma_cross_context__natr_14` | 0.01018 | 1.1026 |
| 3 | `ma_geometry_ext__px_vs_xlong` | 0.00784 | 0.0282 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00584 | 0.0537 |
| 5 | `ma_geometry__body_to_range` | 0.00554 | 0.0238 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00538 | 0.1079 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00350 | 0.0125 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00253 | 0.0227 |
| 9 | `ma_geometry_ext__px_above_long_frac_50` | 0.00248 | 0.0315 |
| 10 | `ma_cross_context__rvol_ratio_10_50` | 0.00224 | 0.0332 |
| 11 | `ma_geometry__n_cross_50` | 0.00203 | 0.0286 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00197 | 0.0144 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00193 | 0.0504 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00186 | 0.0204 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 3.38 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.29 ✅ |
| `ma_cross_context__vol_rank_200` | 2.14 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.01 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.62 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.57 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 1.55 ✅ |
| `ma_cross_context__natr_14` | 1.45 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.44 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.40 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.37 ✅ |
| `ma_geometry__n_cross_50` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01068, top_mi=1.1026, max_vif=3.38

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
