# Feature Lab: pp_near_fa_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__atr_vs_dist` | 0.00625 | 0.0183 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.00610 | 0.0121 |
| 3 | `ma_geometry__dist_max_20` | 0.00444 | 0.0128 |
| 4 | `ma_cross_context__adx_change_1` | 0.00249 | 0.0303 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00243 | 0.0497 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00228 | 0.0268 |
| 7 | `ma_geometry__dist_std_20` | 0.00201 | 0.0268 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00169 | 0.0019 |
| 9 | `ma_geometry__n_cross_50` | 0.00153 | 0.0000 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00128 | 0.0019 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00118 | 0.0343 |
| 12 | `ma_geometry__bar_above_long` | 0.00101 | 0.0178 |
| 13 | `ma_cross_context__di_agree_dir` | 0.00054 | 0.0323 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00001 | 0.0525 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.32 ✅ |
| `ma_geometry__dist_max_20` | 2.58 ✅ |
| `ma_cross_context__dist_high_w2` | 2.21 ✅ |
| `ma_geometry__dist_std_20` | 2.18 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.03 ✅ |
| `ma_geometry__bar_above_long` | 1.80 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.62 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.56 ✅ |
| `ma_cross_context__adx_change_1` | 1.41 ✅ |
| `ma_cross_context__di_agree_dir` | 1.40 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.37 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.19 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.15 ✅ |
| `ma_geometry__n_cross_50` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00625, top_mi=0.0525, max_vif=3.32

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_ext_atr_vs_dist](plots/joint_ma_geometry_ext_atr_vs_dist.png)
