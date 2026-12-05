# Feature Lab: t2_dash_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.02795 | 0.0151 |
| 2 | `ma_cross_context__adx_28` | 0.00952 | 0.0011 |
| 3 | `ma_cross_context__cusum_flips_96` | 0.00850 | 0.0137 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00770 | 0.0135 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00641 | 0.0111 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00543 | 0.0515 |
| 7 | `ma_cross_context__di_plus` | 0.00471 | 0.0127 |
| 8 | `ma_cross_context__di_ratio` | 0.00420 | 0.0096 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00388 | 0.0350 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00370 | 0.0083 |
| 11 | `ma_geometry__n_cross_50` | 0.00324 | 0.0420 |
| 12 | `ma_cross_context__di_agree_dir` | 0.00070 | 0.0100 |
| 13 | `ma_geometry__slope_short_streak` | 0.00004 | 0.0489 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.42 ⚠️ |
| `ma_cross_context__di_plus` | 5.53 ⚠️ |
| `ma_cross_context__pos_in_w1` | 3.48 ✅ |
| `ma_cross_context__dist_high_w1` | 2.38 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.92 ✅ |
| `ma_cross_context__adx_28` | 1.48 ✅ |
| `ma_geometry__n_cross_50` | 1.44 ✅ |
| `ma_geometry__slope_short_streak` | 1.40 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.38 ✅ |
| `ma_cross_context__vol_x_adx` | 1.34 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_cross_context__di_agree_dir` | 1.15 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02795, top_mi=0.0515, max_vif=6.42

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
