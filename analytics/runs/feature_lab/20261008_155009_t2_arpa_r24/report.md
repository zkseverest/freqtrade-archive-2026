# Feature Lab: t2_arpa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01608 | 0.0237 |
| 2 | `ma_geometry__body` | 0.01181 | 0.0250 |
| 3 | `ma_geometry_ext__px_vs_mid` | 0.01116 | 0.0155 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.01081 | 0.0477 |
| 5 | `ma_cross_context__bars_since_high_w1` | 0.00973 | 0.0183 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00911 | 0.0578 |
| 7 | `ma_cross_context__cusum_net_f` | 0.00840 | 0.0293 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00747 | 0.0209 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00726 | 0.0441 |
| 10 | `ma_cross_context__range_w1` | 0.00686 | 0.0498 |
| 11 | `ma_geometry__bar_range` | 0.00607 | 0.0183 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00588 | 0.2472 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00567 | 0.0152 |
| 14 | `ma_geometry__slope_short_streak` | 0.00538 | 0.0465 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 6.34 ⚠️ |
| `ma_geometry__body` | 5.33 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 2.96 ✅ |
| `ma_cross_context__pos_in_m1` | 2.81 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.70 ✅ |
| `ma_cross_context__vol_rank_200` | 1.66 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.56 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.52 ✅ |
| `ma_geometry__slope_short_streak` | 1.47 ✅ |
| `ma_cross_context__range_w1` | 1.43 ✅ |
| `ma_geometry__bar_range` | 1.39 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.39 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01608, top_mi=0.2472, max_vif=6.34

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
