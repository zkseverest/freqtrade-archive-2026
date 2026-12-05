# Feature Lab: pp_hbar_ch_mae12_w24

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **0**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.02376 | 0.0000 |
| 2 | `ma_cross_context__parkinson_20` | 0.00934 | 0.0000 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00700 | 0.0000 |
| 4 | `ma_geometry__body_to_range` | 0.00524 | 0.0000 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00462 | 0.0000 |
| 6 | `ma_geometry__dist_std_20` | 0.00430 | 0.0000 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00417 | 0.0000 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00412 | 0.0000 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00374 | 0.0000 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00277 | 0.0000 |
| 11 | `ma_cross_context__cusum_net_f` | 0.00263 | 0.0000 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00196 | 0.0000 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00184 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.50 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.45 ✅ |
| `ma_cross_context__cusum_net_f` | 3.16 ✅ |
| `ma_cross_context__adx_rank_200` | 2.64 ✅ |
| `ma_cross_context__dist_low_w1` | 2.17 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.75 ✅ |
| `ma_geometry__dist_std_20` | 1.49 ✅ |
| `ma_cross_context__pos_in_m1` | 1.39 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.27 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02376, top_mi=0.0000, max_vif=3.50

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

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
