# Feature Lab: pp_band_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.00934 | 0.0311 |
| 2 | `ma_geometry_ext__ma_long_env_pos` | 0.00741 | 0.0028 |
| 3 | `ma_geometry__prev_state_len` | 0.00589 | 0.0134 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00551 | 0.0029 |
| 5 | `ma_cross_context__di_ratio` | 0.00414 | 0.0019 |
| 6 | `ma_geometry__body` | 0.00310 | 0.0000 |
| 7 | `ma_geometry_ext__dist_reg_slope_10` | 0.00303 | 0.0103 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00236 | 0.0161 |
| 9 | `ma_cross_context__squeeze_age` | 0.00221 | 0.0035 |
| 10 | `ma_geometry__efficiency_20` | 0.00192 | 0.0313 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00156 | 0.0034 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00123 | 0.0302 |
| 13 | `ma_geometry__dist_min_20` | 0.00119 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 3.60 ✅ |
| `ma_geometry__dist_min_20` | 3.08 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.84 ✅ |
| `ma_cross_context__di_ratio` | 2.61 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.29 ✅ |
| `ma_geometry__body` | 2.24 ✅ |
| `ma_cross_context__pos_in_w2` | 2.08 ✅ |
| `ma_cross_context__dist_low_w1` | 1.83 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.39 ✅ |
| `ma_cross_context__adx_change_1` | 1.23 ✅ |
| `ma_geometry__prev_state_len` | 1.20 ✅ |
| `ma_cross_context__squeeze_age` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.00934, top_mi=0.0313, max_vif=3.60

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
