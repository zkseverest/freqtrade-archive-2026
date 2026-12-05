# Feature Lab: t2_enj_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_pct_rank_200` | 0.01873 | 0.0378 |
| 2 | `ma_cross_context__adx_slope_5` | 0.00997 | 0.0235 |
| 3 | `ma_geometry__dist_z_50` | 0.00662 | 0.0175 |
| 4 | `ma_geometry__dist_max_20` | 0.00518 | 0.0448 |
| 5 | `ma_cross_context__adx_28` | 0.00500 | 0.0271 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.00462 | 0.0271 |
| 7 | `ma_geometry_ext__short_vs_mid` | 0.00368 | 0.0042 |
| 8 | `ma_geometry__dist` | 0.00354 | 0.0290 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00331 | 0.0035 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00255 | 0.0092 |
| 11 | `ma_geometry__n_cross_50` | 0.00248 | 0.0128 |
| 12 | `ma_geometry__dist_min_20` | 0.00243 | 0.0388 |
| 13 | `ma_geometry__n_cross_100` | 0.00222 | 0.0346 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_28` | 5.10 ⚠️ |
| `ma_cross_context__adx_fast_slow` | 4.74 ✅ |
| `ma_geometry_ext__short_vs_mid` | 4.69 ✅ |
| `ma_geometry__dist_min_20` | 3.59 ✅ |
| `ma_cross_context__adx_rank_200` | 3.03 ✅ |
| `ma_geometry__dist_max_20` | 2.99 ✅ |
| `ma_geometry__dist_z_50` | 2.77 ✅ |
| `ma_geometry__dist` | 2.16 ✅ |
| `ma_geometry__n_cross_50` | 2.04 ✅ |
| `ma_geometry__n_cross_100` | 1.95 ✅ |
| `ma_cross_context__adx_slope_5` | 1.59 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.09 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01873, top_mi=0.0448, max_vif=5.10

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
