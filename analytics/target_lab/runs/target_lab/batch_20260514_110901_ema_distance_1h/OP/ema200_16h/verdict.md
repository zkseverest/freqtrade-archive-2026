# Target Lab Report: OP_ema200_16h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.316 | 1.5/2.5 | |
| default | Win Rate | 71.88% | 0.50/0.55 | |
| default | IC | 0.7941 | 0.02/0.04 | |
| default | Stability σ | 4.734 | 1.5/1.0 | |
| default | Tradability | 95.23% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.316 vs 1.5/2.5 → ✅
- Win Rate: 0.719 vs 0.5/0.55 → ✅
- IC: 0.794 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.734 vs 1.5/1.0 → ❌
- Tradability: 0.952 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json