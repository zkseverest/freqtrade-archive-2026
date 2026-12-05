# Feature Lab: orderflow_eth_1h

**Target:** `atr_ratio` {'horizon': 12, 'atr_period': 14}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20240701-20260501`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **48**
- After quality filter: **48**
- After correlation prune: **37**
- After MI top-N: **30**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `orderflow__cvd_spot_48` | 0.10825 | 0.0432 |
| 2 | `orderflow__ntr_z_spot_50` | 0.08695 | 0.0130 |
| 3 | `orderflow__ntr_z_spot_100` | 0.05021 | 0.0191 |
| 4 | `orderflow__vol_z_spot_50` | 0.04282 | 0.0065 |
| 5 | `orderflow__divergence_spot_24` | 0.03818 | 0.0067 |
| 6 | `orderflow__disp_z_spot` | 0.03563 | 0.0026 |
| 7 | `orderflow__cvd_spot_24` | 0.02819 | 0.0284 |
| 8 | `orderflow__effort_result` | 0.01941 | 0.0132 |
| 9 | `orderflow__vol_z_spot_100` | 0.01825 | 0.0077 |
| 10 | `orderflow__avgtr_z` | 0.01693 | 0.0259 |
| 11 | `orderflow__xm_cvd24_diff` | 0.01183 | 0.0224 |
| 12 | `orderflow__cvd_6` | 0.01182 | 0.0070 |
| 13 | `orderflow__delta_persist_spot_24` | 0.01116 | 0.0187 |
| 14 | `orderflow__delta_persist_spot_6` | 0.01068 | 0.0109 |
| 15 | `orderflow__cvd_spot_6` | 0.00796 | 0.0146 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `orderflow__vol_z_spot_50` | 39.55 ❌ |
| `orderflow__vol_z_spot_100` | 38.58 ❌ |
| `orderflow__ntr_z_spot_100` | 38.42 ❌ |
| `orderflow__ntr_z_spot_50` | 36.04 ❌ |
| `orderflow__disp_z_spot` | 9.22 ⚠️ |
| `orderflow__cvd_spot_24` | 7.43 ⚠️ |
| `orderflow__xm_cvd24_diff` | 5.92 ⚠️ |
| `orderflow__effort_result` | 3.71 ✅ |
| `orderflow__cvd_spot_6` | 3.43 ✅ |
| `orderflow__delta_persist_spot_24` | 3.27 ✅ |
| `orderflow__delta_persist_spot_6` | 3.21 ✅ |
| `orderflow__avgtr_z` | 2.31 ✅ |
| `orderflow__cvd_spot_48` | 2.23 ✅ |
| `orderflow__cvd_6` | 1.69 ✅ |
| `orderflow__divergence_spot_24` | 1.55 ✅ |

## Decision

**REWORK** — final=15, top_perm=0.10825, top_mi=0.0432, max_vif=39.55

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

![joint_orderflow_cvd_spot_48](plots/joint_orderflow_cvd_spot_48.png)

![joint_orderflow_ntr_z_spot_100](plots/joint_orderflow_ntr_z_spot_100.png)

![joint_orderflow_ntr_z_spot_50](plots/joint_orderflow_ntr_z_spot_50.png)
