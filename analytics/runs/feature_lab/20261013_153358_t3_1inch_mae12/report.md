# Feature Lab: t3_1inch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.07887 | 0.0406 |
| 2 | `ma_cross_context__di_plus` | 0.01934 | 0.0537 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01844 | 0.0223 |
| 4 | `ma_geometry__slope_long_10` | 0.01378 | 0.0454 |
| 5 | `ma_geometry__upper_wick` | 0.01180 | 0.0217 |
| 6 | `ma_cross_context__vol_x_adx` | 0.01129 | 0.0694 |
| 7 | `ma_geometry__bar_range` | 0.00899 | 0.0344 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00882 | 0.0065 |
| 9 | `ma_cross_context__adx_change_1` | 0.00783 | 0.0001 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00680 | 0.0393 |
| 11 | `ma_cross_context__di_minus` | 0.00502 | 0.0818 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00394 | 0.0101 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00339 | 0.0114 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.25 ⚠️ |
| `ma_cross_context__adx_rank_200` | 3.62 ✅ |
| `ma_cross_context__vol_rank_200` | 3.33 ✅ |
| `ma_cross_context__di_plus` | 2.13 ✅ |
| `ma_cross_context__di_minus` | 2.06 ✅ |
| `ma_cross_context__pos_in_w1` | 1.91 ✅ |
| `ma_geometry__bar_range` | 1.64 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_geometry__slope_long_10` | 1.47 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.31 ✅ |
| `ma_geometry__upper_wick` | 1.26 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.07887, top_mi=0.0818, max_vif=6.25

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
