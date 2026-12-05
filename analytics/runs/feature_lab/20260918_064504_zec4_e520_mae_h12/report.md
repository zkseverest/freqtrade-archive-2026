# Feature Lab: zec4_e520_mae_h12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.01518 | 0.0249 |
| 2 | `ma_geometry__px_vs_long_pct` | 0.01367 | 0.0000 |
| 3 | `ma_geometry__dist_lag3` | 0.01240 | 0.0000 |
| 4 | `ma_geometry__body` | 0.00849 | 0.0000 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00788 | 0.0090 |
| 6 | `ma_geometry_ext__curv_short_5` | 0.00760 | 0.0293 |
| 7 | `ma_geometry__approach_gap` | 0.00741 | 0.0231 |
| 8 | `ma_cross_context__bb_width_20` | 0.00508 | 0.0233 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00376 | 0.0355 |
| 10 | `ma_geometry__dist_min_20` | 0.00332 | 0.0000 |
| 11 | `ma_geometry__dist_std_20` | 0.00294 | 0.0243 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00265 | 0.0022 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00197 | 0.0301 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00173 | 0.0093 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 5.30 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 4.11 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.52 ✅ |
| `ma_geometry__body` | 2.99 ✅ |
| `ma_cross_context__atr_change_10` | 2.98 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.70 ✅ |
| `ma_geometry__dist_min_20` | 2.62 ✅ |
| `ma_geometry__dist_std_20` | 1.82 ✅ |
| `ma_cross_context__vol_rank_200` | 1.65 ✅ |
| `ma_cross_context__dist_high_w2` | 1.56 ✅ |
| `ma_cross_context__bb_width_20` | 1.41 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.26 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.24 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01518, top_mi=0.0355, max_vif=5.30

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

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
