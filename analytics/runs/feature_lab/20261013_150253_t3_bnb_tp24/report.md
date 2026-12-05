# Feature Lab: t3_bnb_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__gap_high_w1_m1` | 0.00884 | 0.0098 |
| 2 | `ma_geometry__bar_range` | 0.00865 | 0.0107 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.00835 | 0.0000 |
| 4 | `ma_geometry__n_cross_100` | 0.00805 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.00625 | 0.0119 |
| 6 | `ma_geometry_ext__curv_short_5` | 0.00588 | 0.0215 |
| 7 | `ma_geometry__body` | 0.00533 | 0.0214 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00408 | 0.0001 |
| 9 | `ma_geometry__efficiency_20` | 0.00264 | 0.0200 |
| 10 | `ma_cross_context__adx_14` | 0.00192 | 0.0000 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00181 | 0.0191 |
| 12 | `ma_cross_context__di_plus` | 0.00166 | 0.0000 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00154 | 0.0000 |
| 14 | `ma_geometry__slope_agree` | 0.00101 | 0.0259 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.51 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.26 ✅ |
| `ma_cross_context__adx_14` | 2.25 ✅ |
| `ma_cross_context__di_plus` | 2.25 ✅ |
| `ma_cross_context__atr_change_10` | 2.09 ✅ |
| `ma_geometry__bar_range` | 1.71 ✅ |
| `ma_geometry__body` | 1.69 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.53 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.49 ✅ |
| `ma_geometry__efficiency_20` | 1.40 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.33 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.12 ✅ |
| `ma_geometry__slope_agree` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00884, top_mi=0.0259, max_vif=2.51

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
