# Feature Lab: ma2h_ada_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.5, 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **ARCHIVE**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **87**
- After MI top-N: **60**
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
