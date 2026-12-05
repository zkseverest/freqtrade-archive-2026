# Feature Lab: pp_band_fa_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.01435 | 0.0197 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00935 | 0.0000 |
| 3 | `ma_cross_context__atr_change_10` | 0.00862 | 0.0043 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00770 | 0.0454 |
| 5 | `ma_cross_context__natr_14` | 0.00662 | 0.0294 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00568 | 0.0189 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00539 | 0.0173 |
| 8 | `ma_cross_context__squeeze_age` | 0.00434 | 0.0055 |
| 9 | `ma_geometry__slope_agree` | 0.00404 | 0.0140 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00380 | 0.0114 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00330 | 0.0004 |
| 12 | `ma_geometry_ext__mid_vs_long` | 0.00283 | 0.0150 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00219 | 0.0208 |
| 14 | `ma_geometry__n_cross_100` | 0.00208 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.32 ✅ |
| `ma_cross_context__atr_change_10` | 3.28 ✅ |
| `ma_cross_context__vol_rank_200` | 2.00 ✅ |
| `ma_cross_context__natr_14` | 1.59 ✅ |
| `ma_cross_context__squeeze_age` | 1.27 ✅ |
| `ma_geometry__bar_range` | 1.24 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 1.20 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.16 ✅ |
| `ma_geometry__slope_agree` | 1.14 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.13 ✅ |
| `ma_cross_context__dist_low_m1` | 1.12 ✅ |
| `ma_geometry__n_cross_100` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01435, top_mi=0.0454, max_vif=3.32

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
