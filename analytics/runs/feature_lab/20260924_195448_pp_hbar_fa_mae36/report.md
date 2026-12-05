# Feature Lab: pp_hbar_fa_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01323 | 0.0128 |
| 2 | `ma_geometry__dist_z_50` | 0.01186 | 0.0658 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00814 | 0.0268 |
| 4 | `ma_geometry__approach_gap` | 0.00617 | 0.0160 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00552 | 0.0029 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00534 | 0.0268 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00335 | 0.0208 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00226 | 0.0261 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00211 | 0.0185 |
| 10 | `ma_cross_context__squeeze_age` | 0.00191 | 0.0014 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00135 | 0.0327 |
| 12 | `ma_cross_context__di_minus` | 0.00125 | 0.0252 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00121 | 0.0354 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_pos_s` | 9.29 ⚠️ |
| `ma_cross_context__cusum_net_s` | 9.18 ⚠️ |
| `ma_cross_context__cusum_bars_since_s` | 2.97 ✅ |
| `ma_cross_context__vol_rank_200` | 2.92 ✅ |
| `ma_cross_context__vol_x_adx` | 2.56 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.02 ✅ |
| `ma_geometry__dist_z_50` | 1.71 ✅ |
| `ma_cross_context__bb_width_20` | 1.49 ✅ |
| `ma_cross_context__di_minus` | 1.42 ✅ |
| `ma_cross_context__squeeze_age` | 1.35 ✅ |
| `ma_cross_context__dist_low_w1` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01323, top_mi=0.0658, max_vif=9.29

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
