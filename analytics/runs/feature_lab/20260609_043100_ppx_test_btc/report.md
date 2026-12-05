# Feature Lab: ppx_test_btc

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **20**
- After quality filter: **20**
- After correlation prune: **16**
- After MI top-N: **16**
- After permutation importance: **8**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_uncertainty_96` | 0.01467 | 0.0000 |
| 2 | `prediction_proxy__ppx_momentum_12` | 0.01022 | 0.0069 |
| 3 | `prediction_proxy__ppx_flip_rate_48` | 0.00703 | 0.0213 |
| 4 | `prediction_proxy__ppx_momentum_96` | 0.00400 | 0.0147 |
| 5 | `prediction_proxy__ppx_uncertainty_12` | 0.00339 | 0.0000 |
| 6 | `prediction_proxy__ppx_flip_rate_24` | 0.00297 | 0.0000 |
| 7 | `prediction_proxy__ppx_flip_rate_12` | 0.00160 | 0.0000 |
| 8 | `prediction_proxy__ppx_consensus_96` | 0.00001 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `prediction_proxy__ppx_flip_rate_24` | 3.09 ✅ |
| `prediction_proxy__ppx_flip_rate_48` | 2.20 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 2.11 ✅ |
| `prediction_proxy__ppx_uncertainty_12` | 1.27 ✅ |
| `prediction_proxy__ppx_momentum_12` | 1.08 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.08 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.07 ✅ |
| `prediction_proxy__ppx_consensus_96` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=8, top_perm=0.01467, top_mi=0.0213, max_vif=3.09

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

![joint_prediction_proxy_ppx_flip_rate_48](plots/joint_prediction_proxy_ppx_flip_rate_48.png)

![joint_prediction_proxy_ppx_momentum_12](plots/joint_prediction_proxy_ppx_momentum_12.png)

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)
