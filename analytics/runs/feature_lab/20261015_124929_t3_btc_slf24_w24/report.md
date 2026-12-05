# Feature Lab: t3_btc_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.04500 | 0.0276 |
| 2 | `ma_geometry__bar_range` | 0.02820 | 0.0000 |
| 3 | `ma_geometry__lower_wick` | 0.02763 | 0.0000 |
| 4 | `ma_cross_context__vol_rank_200` | 0.02030 | 0.0494 |
| 5 | `ma_cross_context__cusum_net_f` | 0.00983 | 0.0619 |
| 6 | `ma_cross_context__di_minus` | 0.00977 | 0.0208 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00928 | 0.0643 |
| 8 | `ma_cross_context__adx_change_1` | 0.00672 | 0.0062 |
| 9 | `ma_geometry__n_cross_100` | 0.00633 | 0.0518 |
| 10 | `ma_cross_context__atr_change_10` | 0.00471 | 0.0211 |
| 11 | `ma_geometry__prev_state_len` | 0.00322 | 0.0231 |
| 12 | `ma_geometry__dist_acc` | 0.00300 | 0.0000 |
| 13 | `ma_geometry__dist_max_20` | 0.00191 | 0.0000 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00110 | 0.0230 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.79 ✅ |
| `ma_cross_context__vol_x_adx` | 2.04 ✅ |
| `ma_cross_context__di_minus` | 1.85 ✅ |
| `ma_geometry__bar_range` | 1.81 ✅ |
| `ma_geometry__lower_wick` | 1.71 ✅ |
| `ma_geometry__prev_state_len` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.61 ✅ |
| `ma_geometry__n_cross_100` | 1.59 ✅ |
| `ma_cross_context__adx_change_1` | 1.45 ✅ |
| `ma_geometry__dist_acc` | 1.41 ✅ |
| `ma_cross_context__atr_change_10` | 1.37 ✅ |
| `ma_geometry__dist_max_20` | 1.34 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.18 ✅ |
| `ma_cross_context__cusum_net_f` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04500, top_mi=0.0643, max_vif=2.79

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
