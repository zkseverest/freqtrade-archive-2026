# Feature Lab: pp_bch_ch_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **100**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03439 | 0.0151 |
| 2 | `ma_geometry__max_div_since_cross` | 0.01791 | 0.0084 |
| 3 | `ma_geometry_ext__slope_rank_short_100` | 0.01279 | 0.0140 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01195 | 0.0101 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.01081 | 0.0280 |
| 6 | `ma_cross_context__di_ratio` | 0.00999 | 0.0050 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00995 | 0.0101 |
| 8 | `ma_geometry__dist_min_20` | 0.00915 | 0.0143 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00908 | 0.0153 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00894 | 0.0096 |
| 11 | `ma_geometry__dist_lag1` | 0.00888 | 0.0067 |
| 12 | `ma_geometry__bar_above_long` | 0.00711 | 0.0192 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00683 | 0.0138 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00637 | 0.0118 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.31 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 4.94 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.44 ✅ |
| `ma_geometry__bar_above_long` | 4.08 ✅ |
| `ma_geometry__dist_lag1` | 2.44 ✅ |
| `ma_geometry__dist_min_20` | 2.40 ✅ |
| `ma_cross_context__dist_high_w1` | 2.33 ✅ |
| `ma_cross_context__di_ratio` | 1.92 ✅ |
| `ma_cross_context__parkinson_20` | 1.58 ✅ |
| `ma_cross_context__vol_rank_200` | 1.57 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.20 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.17 ✅ |
| `ma_geometry__max_div_since_cross` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03439, top_mi=0.0280, max_vif=5.31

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)

![joint_ma_geometry_max_div_since_cross](plots/joint_ma_geometry_max_div_since_cross.png)
