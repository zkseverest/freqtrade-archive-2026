# Feature Lab: t3_bnb_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_geometry__slope_long_r2_20` | 0.01014 | 0.0000 |
| 2 | `ma_cross_context__atr_change_10` | 0.00998 | 0.0108 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.00749 | 0.0000 |
| 4 | `ma_cross_context__parkinson_20` | 0.00631 | 0.0000 |
| 5 | `ma_geometry__dist_std_20` | 0.00496 | 0.0000 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00492 | 0.0076 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00465 | 0.0507 |
| 8 | `ma_geometry_ext__px_vs_mid` | 0.00425 | 0.0000 |
| 9 | `ma_geometry_ext__short_vs_mid` | 0.00407 | 0.0012 |
| 10 | `ma_cross_context__bb_width_20` | 0.00378 | 0.0019 |
| 11 | `ma_geometry__approach_gap` | 0.00274 | 0.0038 |
| 12 | `ma_geometry__dist_pct` | 0.00273 | 0.0000 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00205 | 0.0088 |
| 14 | `ma_geometry__prev_state_len` | 0.00203 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.51 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.86 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 7.22 ⚠️ |
| `ma_geometry_ext__short_vs_mid` | 4.40 ✅ |
| `ma_geometry__dist_std_20` | 3.07 ✅ |
| `ma_geometry__dist_pct` | 2.82 ✅ |
| `ma_cross_context__dist_high_w1` | 2.35 ✅ |
| `ma_cross_context__vol_rank_200` | 1.99 ✅ |
| `ma_geometry__prev_state_len` | 1.82 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.72 ✅ |
| `ma_cross_context__atr_change_10` | 1.67 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.51 ✅ |
| `ma_geometry__approach_gap` | 1.32 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01014, top_mi=0.0507, max_vif=9.51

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

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
