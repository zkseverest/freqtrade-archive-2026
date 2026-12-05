# Target Lab Report: ADA_sma50_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.921 | 1.5/2.5 | |
| default | Win Rate | 77.35% | 0.50/0.55 | |
| default | IC | 0.6484 | 0.02/0.04 | |
| default | Stability σ | 8.129 | 1.5/1.0 | |
| default | Tradability | 77.39% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.921 vs 1.5/2.5 → ✅
- Win Rate: 0.774 vs 0.5/0.55 → ✅
- IC: 0.648 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.129 vs 1.5/1.0 → ❌
- Tradability: 0.774 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json