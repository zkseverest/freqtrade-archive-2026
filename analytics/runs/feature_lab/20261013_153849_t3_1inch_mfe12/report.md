# Feature Lab: t3_1inch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__atr_vs_dist` | 0.02710 | 0.0217 |
| 2 | `ma_cross_context__cusum_flips_96` | 0.01490 | 0.0170 |
| 3 | `ma_geometry__efficiency_20` | 0.00958 | 0.0000 |
| 4 | `ma_cross_context__di_ratio` | 0.00954 | 0.0156 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00667 | 0.0256 |
| 6 | `ma_geometry__slope_long_10` | 0.00354 | 0.0137 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00290 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00281 | 0.0323 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00263 | 0.0389 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00212 | 0.0184 |
| 11 | `ma_cross_context__adx_14` | 0.00186 | 0.0000 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00176 | 0.0052 |
| 13 | `ma_geometry_ext__px_vs_mid` | 0.00133 | 0.0000 |
| 14 | `ma_cross_context__parkinson_20` | 0.00055 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_short_5` | 8.50 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 8.18 ⚠️ |
| `ma_geometry__slope_long_10` | 6.52 ⚠️ |
| `ma_cross_context__cusum_net_s` | 5.16 ⚠️ |
| `ma_cross_context__cusum_fill_pos_s` | 4.74 ✅ |
| `ma_cross_context__di_ratio` | 3.69 ✅ |
| `ma_cross_context__pos_in_w1` | 3.01 ✅ |
| `ma_cross_context__dist_low_w2` | 1.18 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.17 ✅ |
| `ma_cross_context__adx_14` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_cross_context__parkinson_20` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.07 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02710, top_mi=0.0389, max_vif=8.50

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

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_atr_vs_dist](plots/joint_ma_geometry_ext_atr_vs_dist.png)
