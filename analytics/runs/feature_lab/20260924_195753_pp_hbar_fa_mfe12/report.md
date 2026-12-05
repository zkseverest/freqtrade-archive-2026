# Feature Lab: pp_hbar_fa_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_high_w2` | 0.00917 | 0.0020 |
| 2 | `ma_cross_context__adx_14` | 0.00796 | 0.0191 |
| 3 | `ma_geometry_ext__dist_reg_slope_10` | 0.00694 | 0.0197 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.00684 | 0.0096 |
| 5 | `ma_geometry__efficiency_20` | 0.00584 | 0.0190 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00565 | 0.0224 |
| 7 | `ma_cross_context__cusum_fill_pos_s` | 0.00487 | 0.0128 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00454 | 0.0317 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00421 | 0.0143 |
| 10 | `ma_cross_context__atr_change_10` | 0.00400 | 0.0174 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00354 | 0.0331 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00336 | 0.0084 |
| 13 | `ma_cross_context__range_w1` | 0.00313 | 0.0027 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00246 | 0.0033 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.99 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 4.66 ✅ |
| `ma_cross_context__vol_rank_200` | 1.98 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.73 ✅ |
| `ma_cross_context__dist_high_w2` | 1.66 ✅ |
| `ma_cross_context__adx_14` | 1.66 ✅ |
| `ma_cross_context__atr_change_10` | 1.61 ✅ |
| `ma_cross_context__range_w1` | 1.50 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.47 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.19 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.17 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00917, top_mi=0.0331, max_vif=5.99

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_dist_reg_slope_10](plots/joint_ma_geometry_ext_dist_reg_slope_10.png)
