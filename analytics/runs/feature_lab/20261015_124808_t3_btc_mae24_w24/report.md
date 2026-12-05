# Feature Lab: t3_btc_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.07507 | 0.0349 |
| 2 | `ma_cross_context__vol_rank_200` | 0.03624 | 0.0714 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01089 | 0.0040 |
| 4 | `ma_cross_context__parkinson_20` | 0.01081 | 0.0652 |
| 5 | `ma_geometry__n_cross_100` | 0.00990 | 0.0000 |
| 6 | `ma_geometry__bar_range` | 0.00972 | 0.0391 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00688 | 0.0358 |
| 8 | `ma_geometry__dist_acc` | 0.00674 | 0.0000 |
| 9 | `ma_cross_context__atr_change_10` | 0.00651 | 0.0283 |
| 10 | `ma_cross_context__adx_14` | 0.00579 | 0.0041 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00357 | 0.0534 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00349 | 0.0273 |
| 13 | `ma_geometry__bar_above_long` | 0.00179 | 0.0000 |
| 14 | `ma_geometry__lower_wick` | 0.00151 | 0.0392 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 4.51 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.68 ✅ |
| `ma_cross_context__atr_change_10` | 3.42 ✅ |
| `ma_cross_context__vol_rank_200` | 3.09 ✅ |
| `ma_cross_context__adx_14` | 3.08 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.07 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.01 ✅ |
| `ma_geometry__bar_range` | 1.79 ✅ |
| `ma_geometry__bar_above_long` | 1.73 ✅ |
| `ma_cross_context__parkinson_20` | 1.64 ✅ |
| `ma_geometry__lower_wick` | 1.58 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.27 ✅ |
| `ma_geometry__dist_acc` | 1.21 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07507, top_mi=0.0714, max_vif=4.51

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
