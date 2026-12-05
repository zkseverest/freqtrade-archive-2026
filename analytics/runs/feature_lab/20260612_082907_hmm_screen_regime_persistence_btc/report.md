# Feature Lab: hmm_screen_regime_persistence_btc

**Target:** `regime_persistence` {'ema_fast': 20, 'ema_slow': 50, 'horizon': 24}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **16**
- After quality filter: **15**
- After correlation prune: **13**
- After MI top-N: **13**
- After permutation importance: **11**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `hmm__hl_volregime_p_high` | 0.03670 | 0.0235 |
| 2 | `hmm__sm_volregime_p_high` | 0.03666 | 0.0096 |
| 3 | `hmm__hl_surprise` | 0.01780 | 0.0027 |
| 4 | `hmm__hl_regime3_surprise` | 0.01716 | 0.0165 |
| 5 | `hmm__hl_volregime_dwell` | 0.00784 | 0.0000 |
| 6 | `hmm__sm_volregime_surprise` | 0.00718 | 0.0105 |
| 7 | `hmm__hl_entropy` | 0.00646 | 0.0049 |
| 8 | `hmm__hl_volregime_surprise` | 0.00504 | 0.0245 |
| 9 | `hmm__hl_regime3_p0` | 0.00298 | 0.0154 |
| 10 | `hmm__hl_regime3_p1` | 0.00252 | 0.0189 |
| 11 | `hmm__hl_regime3_state` | 0.00018 | 0.0100 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `hmm__hl_regime3_p0` | 29.64 ❌ |
| `hmm__hl_regime3_state` | 19.49 ❌ |
| `hmm__hl_regime3_p1` | 9.61 ⚠️ |
| `hmm__hl_regime3_surprise` | 7.56 ⚠️ |
| `hmm__hl_surprise` | 7.13 ⚠️ |
| `hmm__sm_volregime_surprise` | 5.80 ⚠️ |
| `hmm__hl_volregime_p_high` | 4.97 ✅ |
| `hmm__sm_volregime_p_high` | 3.16 ✅ |
| `hmm__hl_volregime_surprise` | 2.66 ✅ |
| `hmm__hl_entropy` | 1.55 ✅ |
| `hmm__hl_volregime_dwell` | 1.17 ✅ |

## Decision

**REWORK** — final=11, top_perm=0.03670, top_mi=0.0245, max_vif=29.64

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

![joint_hmm_hl_surprise](plots/joint_hmm_hl_surprise.png)

![joint_hmm_hl_volregime_p_high](plots/joint_hmm_hl_volregime_p_high.png)

![joint_hmm_sm_volregime_p_high](plots/joint_hmm_sm_volregime_p_high.png)
