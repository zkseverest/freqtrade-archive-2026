# Feature Lab: t3_1000shib_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.03875 | 0.0771 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01635 | 0.0502 |
| 3 | `ma_geometry__dist_std_20` | 0.01556 | 0.0010 |
| 4 | `ma_cross_context__squeeze_age` | 0.01204 | 0.0206 |
| 5 | `ma_cross_context__adx_change_1` | 0.01101 | 0.0328 |
| 6 | `ma_geometry_ext__px_vs_mid` | 0.00581 | 0.0337 |
| 7 | `ma_cross_context__di_minus` | 0.00544 | 0.0277 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00459 | 0.0109 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00438 | 0.0372 |
| 10 | `ma_cross_context__di_plus` | 0.00424 | 0.0506 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00413 | 0.0417 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00289 | 0.0651 |
| 13 | `ma_geometry__dist_acc` | 0.00265 | 0.0242 |
| 14 | `ma_cross_context__cusum_last_sign_f` | 0.00226 | 0.0306 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.12 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 6.46 ⚠️ |
| `ma_cross_context__di_plus` | 2.74 ✅ |
| `ma_cross_context__di_minus` | 2.66 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 2.14 ✅ |
| `ma_cross_context__vol_rank_200` | 2.03 ✅ |
| `ma_geometry__dist_std_20` | 1.82 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.70 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.67 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_cross_context__squeeze_age` | 1.54 ✅ |
| `ma_cross_context__adx_rank_200` | 1.43 ✅ |
| `ma_geometry__dist_acc` | 1.40 ✅ |
| `ma_cross_context__adx_change_1` | 1.37 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03875, top_mi=0.0771, max_vif=7.12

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
