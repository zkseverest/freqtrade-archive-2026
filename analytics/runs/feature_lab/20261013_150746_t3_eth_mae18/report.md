# Feature Lab: t3_eth_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03686 | 0.0336 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01427 | 0.0239 |
| 3 | `ma_cross_context__adx_change_1` | 0.01215 | 0.0207 |
| 4 | `ma_cross_context__cusum_fill_neg_f` | 0.01085 | 0.0076 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00924 | 0.0000 |
| 6 | `ma_geometry__dist_lag5` | 0.00772 | 0.0245 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00685 | 0.0313 |
| 8 | `ma_cross_context__pos_in_w1` | 0.00662 | 0.0416 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00583 | 0.0229 |
| 10 | `ma_geometry__dist_z_50` | 0.00487 | 0.0000 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00354 | 0.0920 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00242 | 0.0000 |
| 13 | `ma_geometry__n_cross_50` | 0.00217 | 0.0312 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00192 | 0.0105 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 9.54 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 9.13 ⚠️ |
| `ma_geometry__dist_lag5` | 5.85 ⚠️ |
| `ma_cross_context__pos_in_w1` | 4.29 ✅ |
| `ma_cross_context__vol_x_adx` | 2.31 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.12 ✅ |
| `ma_cross_context__vol_rank_200` | 2.07 ✅ |
| `ma_geometry__dist_z_50` | 2.01 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.96 ✅ |
| `ma_cross_context__adx_change_1` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.16 ✅ |
| `ma_geometry__n_cross_50` | 1.12 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03686, top_mi=0.0920, max_vif=9.54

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
