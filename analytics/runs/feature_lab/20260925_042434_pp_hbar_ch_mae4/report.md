# Feature Lab: pp_hbar_ch_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist` | 0.02458 | 0.0347 |
| 2 | `ma_geometry__bar_range` | 0.02227 | 0.0000 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01746 | 0.0518 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.01646 | 0.0331 |
| 5 | `ma_cross_context__cusum_bars_since_f` | 0.00861 | 0.0154 |
| 6 | `ma_geometry__body_to_range` | 0.00742 | 0.0130 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00680 | 0.0163 |
| 8 | `ma_geometry__dist_min_20` | 0.00557 | 0.0211 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00493 | 0.0626 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00419 | 0.0000 |
| 11 | `ma_cross_context__cusum_last_sign_s` | 0.00417 | 0.0712 |
| 12 | `ma_geometry__dist_lag5` | 0.00406 | 0.0000 |
| 13 | `ma_geometry__lower_wick` | 0.00355 | 0.0237 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.60 ⚠️ |
| `ma_geometry__dist_min_20` | 3.59 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.33 ✅ |
| `ma_geometry__dist` | 2.86 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 2.02 ✅ |
| `ma_geometry__bar_range` | 1.97 ✅ |
| `ma_geometry__body_to_range` | 1.89 ✅ |
| `ma_geometry__lower_wick` | 1.76 ✅ |
| `ma_cross_context__pos_in_m1` | 1.68 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.46 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.38 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.22 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02458, top_mi=0.0712, max_vif=5.60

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)
