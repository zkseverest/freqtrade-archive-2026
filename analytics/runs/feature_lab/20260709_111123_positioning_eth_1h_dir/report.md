# Feature Lab: positioning_eth_1h_dir

**Target:** `signed_abs_return` {'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **19**
- After quality filter: **16**
- After correlation prune: **16**
- After MI top-N: **16**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `positioning__lsr_global` | 0.48483 | 0.2888 |
| 2 | `positioning__lsr_spread` | 0.05528 | 0.1251 |
| 3 | `positioning__fund_pctl_720` | 0.01570 | 0.1429 |
| 4 | `positioning__oi_value_ratio` | 0.01532 | 0.0657 |
| 5 | `positioning__basis` | 0.01157 | 0.0059 |
| 6 | `positioning__basis_z_168` | 0.00948 | 0.0286 |
| 7 | `positioning__oi_z_100` | 0.00836 | 0.0235 |
| 8 | `positioning__lsr_top_pos` | 0.00823 | 0.0074 |
| 9 | `positioning__oi_chg_1` | 0.00204 | 0.0000 |
| 10 | `positioning__oi_price_div_6` | 0.00138 | 0.0056 |
| 11 | `positioning__fund_x_oi` | 0.00100 | 0.0272 |
| 12 | `positioning__taker_ratio` | 0.00027 | 0.0003 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `positioning__oi_z_100` | 1.56 ✅ |
| `positioning__fund_x_oi` | 1.46 ✅ |
| `positioning__fund_pctl_720` | 1.30 ✅ |
| `positioning__basis_z_168` | 1.29 ✅ |
| `positioning__basis` | 1.28 ✅ |
| `positioning__lsr_spread` | 1.27 ✅ |
| `positioning__lsr_global` | 1.22 ✅ |
| `positioning__lsr_top_pos` | 1.17 ✅ |
| `positioning__oi_chg_1` | 1.05 ✅ |
| `positioning__oi_value_ratio` | 1.03 ✅ |
| `positioning__taker_ratio` | 1.01 ✅ |
| `positioning__oi_price_div_6` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.48483, top_mi=0.2888, max_vif=1.56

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

![joint_positioning_fund_pctl_720](plots/joint_positioning_fund_pctl_720.png)

![joint_positioning_lsr_global](plots/joint_positioning_lsr_global.png)

![joint_positioning_lsr_spread](plots/joint_positioning_lsr_spread.png)
