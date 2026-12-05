# Feature Lab: extrema_eth_combo_is_raw

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **160**
- After MI top-N: **30**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__macd_hist` | 0.17339 | 0.1809 |
| 2 | `trend__macd` | 0.03471 | 0.1173 |
| 3 | `impulse__stoch_fast_k5` | 0.03422 | 0.0937 |
| 4 | `momentum__roc_10` | 0.02548 | 0.2050 |
| 5 | `impulse__rsi_3` | 0.01770 | 0.0861 |
| 6 | `impulse__ema5_slope` | 0.01770 | 0.1293 |
| 7 | `momentum__stoch_k_9` | 0.01764 | 0.1665 |
| 8 | `smart_money__fvg_bear_resist_dist` | 0.01741 | 0.0892 |
| 9 | `momentum__willr_28` | 0.01708 | 0.1388 |
| 10 | `macd_extended__macd_zscore_50` | 0.01616 | 0.1209 |
| 11 | `momentum__rsi_21` | 0.01463 | 0.1592 |
| 12 | `impulse__mfi_5` | 0.01346 | 0.1146 |
| 13 | `swing_position__swing_pos_48` | 0.01283 | 0.1123 |
| 14 | `levels__dist_pdl` | 0.00987 | 0.1035 |
| 15 | `levels__dist_frac_l` | 0.00946 | 0.1080 |
| 16 | `momentum__willr_14` | 0.00914 | 0.1500 |
| 17 | `smart_money__eqh_dist_50` | 0.00815 | 0.1057 |
| 18 | `smart_money__eqh_dist_20` | 0.00803 | 0.1703 |
| 19 | `momentum__rsi_7` | 0.00686 | 0.1624 |
| 20 | `smart_money__bos_low_dist_10` | 0.00456 | 0.1044 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_7` | 69.13 ❌ |
| `momentum__rsi_21` | 41.17 ❌ |
| `impulse__rsi_3` | 17.40 ❌ |
| `trend__macd_hist` | 12.44 ❌ |
| `momentum__roc_10` | 11.97 ❌ |
| `momentum__stoch_k_9` | 10.96 ❌ |
| `swing_position__swing_pos_48` | 10.87 ❌ |
| `momentum__willr_14` | 10.17 ❌ |
| `momentum__willr_28` | 9.15 ⚠️ |
| `impulse__stoch_fast_k5` | 8.32 ⚠️ |
| `trend__macd` | 8.18 ⚠️ |
| `impulse__ema5_slope` | 7.90 ⚠️ |
| `macd_extended__macd_zscore_50` | 7.51 ⚠️ |
| `smart_money__bos_low_dist_10` | 5.96 ⚠️ |
| `smart_money__eqh_dist_20` | 4.23 ✅ |
| `smart_money__eqh_dist_50` | 4.19 ✅ |
| `levels__dist_pdl` | 4.15 ✅ |
| `levels__dist_frac_l` | 3.71 ✅ |
| `impulse__mfi_5` | 3.66 ✅ |
| `smart_money__fvg_bear_resist_dist` | 3.32 ✅ |

## Decision

**REWORK** — final=20, top_perm=0.17339, top_mi=0.2050, max_vif=69.13

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_impulse_stoch_fast_k5](plots/joint_impulse_stoch_fast_k5.png)

![joint_trend_macd](plots/joint_trend_macd.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
