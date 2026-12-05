# Feature Lab: pp_band_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_low_m1` | 0.02139 | 0.0531 |
| 2 | `ma_cross_context__natr_14` | 0.00995 | 0.0098 |
| 3 | `ma_geometry__slope_short_streak` | 0.00993 | 0.0000 |
| 4 | `ma_geometry__bar_range` | 0.00838 | 0.0360 |
| 5 | `ma_cross_context__adx_28` | 0.00560 | 0.0182 |
| 6 | `ma_geometry__efficiency_20` | 0.00557 | 0.0000 |
| 7 | `ma_geometry__slope_agree` | 0.00525 | 0.0000 |
| 8 | `ma_cross_context__cusum_flips_96` | 0.00393 | 0.0058 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00353 | 0.0005 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00233 | 0.0256 |
| 11 | `ma_geometry__dist_std_20` | 0.00225 | 0.0000 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00203 | 0.0000 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00197 | 0.0000 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00175 | 0.0786 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 1.75 ✅ |
| `ma_geometry_ext__px_vs_mid` | 1.68 ✅ |
| `ma_cross_context__adx_28` | 1.54 ✅ |
| `ma_geometry__slope_short_streak` | 1.46 ✅ |
| `ma_cross_context__natr_14` | 1.27 ✅ |
| `ma_geometry__dist_std_20` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.21 ✅ |
| `ma_cross_context__dist_low_m1` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry__slope_agree` | 1.11 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02139, top_mi=0.0786, max_vif=1.75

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
