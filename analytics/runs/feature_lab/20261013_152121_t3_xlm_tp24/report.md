# Feature Lab: t3_xlm_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_ratio` | 0.02204 | 0.0140 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01543 | 0.0265 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01338 | 0.0015 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00998 | 0.0255 |
| 5 | `ma_cross_context__bb_width_20` | 0.00989 | 0.0195 |
| 6 | `ma_geometry__dist_pct` | 0.00762 | 0.0125 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00758 | 0.0033 |
| 8 | `ma_geometry__dist_acc` | 0.00740 | 0.0217 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00731 | 0.0155 |
| 10 | `ma_cross_context__adx_14` | 0.00605 | 0.0031 |
| 11 | `ma_cross_context__squeeze_age` | 0.00593 | 0.0518 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00528 | 0.0273 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00491 | 0.0208 |
| 14 | `ma_geometry__bar_above_long` | 0.00474 | 0.0355 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_above_long` | 4.53 ✅ |
| `ma_cross_context__di_ratio` | 3.70 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.21 ✅ |
| `ma_cross_context__vol_rank_200` | 2.27 ✅ |
| `ma_cross_context__dist_high_w1` | 2.23 ✅ |
| `ma_geometry__dist_pct` | 2.18 ✅ |
| `ma_cross_context__dist_low_w1` | 2.17 ✅ |
| `ma_cross_context__adx_14` | 1.66 ✅ |
| `ma_cross_context__bb_width_20` | 1.62 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.54 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.36 ✅ |
| `ma_cross_context__squeeze_age` | 1.36 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.33 ✅ |
| `ma_geometry__dist_acc` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02204, top_mi=0.0518, max_vif=4.53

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)
