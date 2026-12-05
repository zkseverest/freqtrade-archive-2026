# Feature Lab: cross_market_eth_1h_dir

**Target:** `signed_abs_return` {'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20240920-20260528`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **13**
- After quality filter: **13**
- After correlation prune: **13**
- After MI top-N: **13**
- After permutation importance: **11**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `cross_market__breadth_ema50` | 0.48864 | 0.3124 |
| 2 | `cross_market__rel_strength_24` | 0.07330 | 0.0283 |
| 3 | `cross_market__rel_strength_72` | 0.03913 | 0.0339 |
| 4 | `cross_market__btc_ret_24` | 0.02060 | 0.1988 |
| 5 | `cross_market__ethbtc_trend_24` | 0.01949 | 0.1550 |
| 6 | `cross_market__rs_rank_168` | 0.01380 | 0.0133 |
| 7 | `cross_market__avg_corr_72` | 0.01159 | 0.1030 |
| 8 | `cross_market__btc_ret_4` | 0.00962 | 0.0324 |
| 9 | `cross_market__btc_ret_1` | 0.00932 | 0.0125 |
| 10 | `cross_market__rel_strength_168` | 0.00657 | 0.0423 |
| 11 | `cross_market__disp_24_z` | 0.00563 | 0.0180 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `cross_market__rel_strength_168` | 4.18 ✅ |
| `cross_market__rs_rank_168` | 3.51 ✅ |
| `cross_market__breadth_ema50` | 2.71 ✅ |
| `cross_market__rel_strength_72` | 2.03 ✅ |
| `cross_market__btc_ret_24` | 1.86 ✅ |
| `cross_market__rel_strength_24` | 1.71 ✅ |
| `cross_market__ethbtc_trend_24` | 1.63 ✅ |
| `cross_market__btc_ret_4` | 1.55 ✅ |
| `cross_market__btc_ret_1` | 1.33 ✅ |
| `cross_market__avg_corr_72` | 1.18 ✅ |
| `cross_market__disp_24_z` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=11, top_perm=0.48864, top_mi=0.3124, max_vif=4.18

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

![joint_cross_market_breadth_ema50](plots/joint_cross_market_breadth_ema50.png)

![joint_cross_market_rel_strength_24](plots/joint_cross_market_rel_strength_24.png)

![joint_cross_market_rel_strength_72](plots/joint_cross_market_rel_strength_72.png)
