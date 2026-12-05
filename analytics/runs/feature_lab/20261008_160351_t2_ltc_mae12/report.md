# Feature Lab: t2_ltc_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.01266 | 0.0378 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.00844 | 0.0346 |
| 3 | `ma_geometry__upper_wick` | 0.00703 | 0.0089 |
| 4 | `ma_geometry_ext__ma_long_env_pos` | 0.00470 | 0.0280 |
| 5 | `ma_geometry__slope_long_20` | 0.00428 | 0.0962 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00331 | 0.0049 |
| 7 | `ma_cross_context__atr_change_10` | 0.00314 | 0.0388 |
| 8 | `ma_geometry__approach_gap` | 0.00165 | 0.0000 |
| 9 | `ma_geometry__efficiency_20` | 0.00108 | 0.0165 |
| 10 | `ma_geometry__prev_state_len` | 0.00097 | 0.0281 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00044 | 0.0379 |
| 12 | `ma_cross_context__bb_width_20` | 0.00036 | 0.0476 |
| 13 | `ma_geometry__slope_agree` | 0.00036 | 0.0000 |
| 14 | `ma_geometry__px_vs_long_pct` | 0.00025 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 4.11 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.97 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.44 ✅ |
| `ma_geometry__prev_state_len` | 1.43 ✅ |
| `ma_geometry__slope_agree` | 1.37 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.30 ✅ |
| `ma_cross_context__bb_width_20` | 1.29 ✅ |
| `ma_geometry__approach_gap` | 1.24 ✅ |
| `ma_cross_context__atr_change_10` | 1.23 ✅ |
| `ma_geometry__slope_long_20` | 1.21 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_geometry__efficiency_20` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01266, top_mi=0.0962, max_vif=4.11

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
