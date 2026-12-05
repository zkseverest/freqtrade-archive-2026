# Feature Lab: atr_hit_21_btc_1h_pinbar

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **ARCHIVE**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **59**
- After MI top-N: **30**
- After permutation importance: **0**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|

## Decision

**ARCHIVE** — final=0, top_perm=0.00000, top_mi=0.0000, max_vif=0.00

**Next steps:**
- Таргет, возможно, непредсказуем текущим пулом фич
- Вернуться в Target Lab — пересмотреть гипотезу
- Попробовать другой горизонт или нормализацию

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
