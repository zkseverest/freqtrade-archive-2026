# Feature Lab: sm_fwdsharpe_h24_btc

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **35**
- After quality filter: **35**
- After correlation prune: **33**
- After MI top-N: **25**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `smart_money__eql_dist_50` | 0.02921 | 0.0034 |
| 2 | `smart_money__fvg_bear_resist_dist` | 0.02193 | 0.0100 |
| 3 | `smart_money__bos_high_dist_20` | 0.02165 | 0.0130 |
| 4 | `smart_money__fvg_bull_support_dist` | 0.01429 | 0.0133 |
| 5 | `smart_money__fvg_bear_count_50` | 0.01299 | 0.0201 |
| 6 | `smart_money__fvg_bear_count_30` | 0.00990 | 0.0194 |
| 7 | `smart_money__ob_bull_dist` | 0.00467 | 0.0245 |
| 8 | `smart_money__bos_high_dist_10` | 0.00173 | 0.0166 |
| 9 | `smart_money__ob_bear_dist` | 0.00168 | 0.0272 |
| 10 | `smart_money__choch_bull` | 0.00014 | 0.0017 |
| 11 | `smart_money__bos_bull_20` | 0.00006 | 0.0011 |
| 12 | `smart_money__in_ob_bull` | 0.00004 | 0.0035 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `smart_money__fvg_bear_resist_dist` | 3.42 ✅ |
| `smart_money__bos_high_dist_20` | 3.10 ✅ |
| `smart_money__eql_dist_50` | 3.04 ✅ |
| `smart_money__fvg_bear_count_30` | 2.65 ✅ |
| `smart_money__fvg_bear_count_50` | 2.50 ✅ |
| `smart_money__bos_high_dist_10` | 2.33 ✅ |
| `smart_money__fvg_bull_support_dist` | 2.31 ✅ |
| `smart_money__bos_bull_20` | 1.51 ✅ |
| `smart_money__choch_bull` | 1.29 ✅ |
| `smart_money__ob_bear_dist` | 1.12 ✅ |
| `smart_money__ob_bull_dist` | 1.08 ✅ |
| `smart_money__in_ob_bull` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.02921, top_mi=0.0272, max_vif=3.42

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

![joint_smart_money_bos_high_dist_20](plots/joint_smart_money_bos_high_dist_20.png)

![joint_smart_money_eql_dist_50](plots/joint_smart_money_eql_dist_50.png)

![joint_smart_money_fvg_bear_resist_dist](plots/joint_smart_money_fvg_bear_resist_dist.png)

## Agent Notes

**Воронка sanity:** 35 → 35 → 33 → 25 → 12 — нормально. Корреляция убрала только 2 фичи (eqh/eql_dist_20 дублировали 50-барные версии). Главные потери на perm-этапе: 25 → 12.

**Mультиколлинеарность: исключительно низкая.** Max VIF = 3.42 — лучший результат из всех FL-прогонов проекта. SMC-признаки конструктивно ортогональны: расстояния (dist), счётчики (count), бинарные (flag) — разные типы информации, не коррелируют.

**Топ-3 предиктора по perm:**
- `eql_dist_50` (0.029): дистанция до Equal Lows — ключевой ликвидностный уровень. Чем ближе к EQL снизу → вероятнее отскок вверх → выше future Sharpe. Доминирует в perm.
- `fvg_bear_resist_dist` (0.022): дистанция до медвежьего FVG сверху — если сопротивление близко, Шарп роста ограничен. Единственная "медвежья" фича в топ-3.
- `bos_high_dist_20` (0.022): расстояние до структурного максимума за 20 баров. Цена далеко от сопротивления структуры → более чистый bullish move → выше Шарп.

**Паттерн MI vs perm:**
- `ob_bull_dist` и `ob_bear_dist` — MI высокий (0.025–0.027), perm умеренный (0.005, 0.002). Order Block дистанции несут нелинейную информацию, XGBoost её частично отдаёт FVG/BOS фичам. Нужно тестировать с large `use_reduced`.
- FVG count > FVG distance по perm: насыщенность рынка дисбалансами важнее конкретного уровня.

**Бинарные признаки слабые:** choch_bull, bos_bull_20, in_ob_bull — perm < 0.001. В качестве числовых предикторов почти бесполезны, но могут дать сигнал через интеракцию с дистанционными фичами в модели.

**Lookahead sanity-check ✅:**
- Нет фич с perm > 0.10 (top_perm = 0.029, в норме).
- Нет HTF-данных в smart_money.py — все признаки causal по конструкции.
- Ratio top-1/top-2 perm = 0.029/0.022 = 1.33 ≤ 2.5 ✅.
- smart_money.py прочитан, shift(1) и shift(2) применены корректно.

**Вывод:** группа `smart_money` несёт реальный сигнал для таргета forward_sharpe_h24. Рекомендация: добавить как одну из групп в полный FL-прогон с остальными группами (trend, momentum, regime) для сравнения выживаемости.
