# Feature Lab: t4_sui_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20250101`
**Decision:** **ARCHIVE**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **0**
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
