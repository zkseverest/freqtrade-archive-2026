# Feature Lab: extrema_eth_combo_oos_raw

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20260101-20260623`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **222**
- After correlation prune: **158**
- After MI top-N: **30**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__stoch_k_9` | 0.03908 | 0.1330 |
| 2 | `trend__macd` | 0.02875 | 0.1613 |
| 3 | `swing_position__dist_to_low_120` | 0.02262 | 0.1098 |
| 4 | `momentum__roc_10` | 0.02094 | 0.1817 |
| 5 | `trend__dmn_14` | 0.01485 | 0.1713 |
| 6 | `smart_money__fvg_bull_support_dist` | 0.01441 | 0.1332 |
| 7 | `macd_extended__macd_zscore_50` | 0.01439 | 0.1632 |
| 8 | `trend__macd_hist` | 0.01327 | 0.1274 |
| 9 | `swing_position__dist_to_low_24` | 0.01255 | 0.1501 |
| 10 | `smart_money__eqh_dist_50` | 0.00693 | 0.1563 |
| 11 | `swing_position__swing_pos_48` | 0.00648 | 0.1508 |
| 12 | `momentum__rsi_50` | 0.00576 | 0.1551 |
| 13 | `levels__dist_pdh` | 0.00576 | 0.1489 |
| 14 | `momentum__roc_20` | 0.00551 | 0.1698 |
| 15 | `smart_money__bos_low_dist_10` | 0.00501 | 0.1095 |
| 16 | `swing_position__dist_to_high_24` | 0.00492 | 0.1665 |
| 17 | `smart_money__eql_dist_50` | 0.00430 | 0.1457 |
| 18 | `levels__dist_frac_l` | 0.00332 | 0.1416 |
| 19 | `levels__dist_pdl` | 0.00256 | 0.1384 |
| 20 | `swing_position__dist_to_high_120` | 0.00033 | 0.1088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_48` | 17.41 ❌ |
| `trend__macd` | 14.94 ❌ |
| `momentum__roc_20` | 10.85 ❌ |
| `momentum__roc_10` | 10.45 ❌ |
| `momentum__rsi_50` | 10.30 ❌ |
| `trend__macd_hist` | 9.97 ⚠️ |
| `smart_money__eql_dist_50` | 9.29 ⚠️ |
| `smart_money__eqh_dist_50` | 8.72 ⚠️ |
| `macd_extended__macd_zscore_50` | 8.02 ⚠️ |
| `smart_money__bos_low_dist_10` | 5.68 ⚠️ |
| `levels__dist_pdl` | 5.60 ⚠️ |
| `trend__dmn_14` | 5.59 ⚠️ |
| `levels__dist_pdh` | 5.41 ⚠️ |
| `swing_position__dist_to_low_24` | 4.88 ✅ |
| `swing_position__dist_to_high_24` | 4.23 ✅ |
| `smart_money__fvg_bull_support_dist` | 4.23 ✅ |
| `momentum__stoch_k_9` | 4.00 ✅ |
| `levels__dist_frac_l` | 3.46 ✅ |
| `swing_position__dist_to_low_120` | 2.69 ✅ |
| `swing_position__dist_to_high_120` | 2.32 ✅ |

## Decision

**REWORK** — final=20, top_perm=0.03908, top_mi=0.1817, max_vif=17.41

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

![joint_momentum_stoch_k_9](plots/joint_momentum_stoch_k_9.png)

![joint_swing_position_dist_to_low_120](plots/joint_swing_position_dist_to_low_120.png)

![joint_trend_macd](plots/joint_trend_macd.png)
