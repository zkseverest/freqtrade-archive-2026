# Feature Lab: pp_band_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02774 | 0.0291 |
| 2 | `ma_geometry__bar_range` | 0.01168 | 0.0096 |
| 3 | `ma_cross_context__dist_low_w1` | 0.00431 | 0.0085 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.00426 | 0.0014 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00386 | 0.0375 |
| 6 | `ma_geometry__dist_std_20` | 0.00310 | 0.0408 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00272 | 0.0000 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00230 | 0.0135 |
| 9 | `ma_geometry__dist_max_20` | 0.00220 | 0.0000 |
| 10 | `ma_cross_context__pos_in_w2` | 0.00203 | 0.0255 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00202 | 0.0141 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00171 | 0.0037 |
| 13 | `ma_geometry_ext__slope_rank_short_100` | 0.00163 | 0.0041 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 2.60 ✅ |
| `ma_cross_context__dist_low_w1` | 2.33 ✅ |
| `ma_geometry__dist_max_20` | 2.24 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.61 ✅ |
| `ma_cross_context__vol_rank_200` | 1.60 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.58 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 1.55 ✅ |
| `ma_geometry__dist_std_20` | 1.54 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.53 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |
| `ma_geometry__bar_range` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02774, top_mi=0.0408, max_vif=2.60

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
