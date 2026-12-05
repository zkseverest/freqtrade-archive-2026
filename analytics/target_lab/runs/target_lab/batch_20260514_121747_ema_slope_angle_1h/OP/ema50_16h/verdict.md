# Target Lab Report: OP_ema50_16h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 39.306 | 1.5/2.5 | |
| default | Win Rate | 74.50% | 0.50/0.55 | |
| default | IC | 0.7193 | 0.02/0.04 | |
| default | Stability σ | 5.253 | 1.5/1.0 | |
| default | Tradability | 61.78% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 39.306 vs 1.5/2.5 → ✅
- Win Rate: 0.745 vs 0.5/0.55 → ✅
- IC: 0.719 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.253 vs 1.5/1.0 → ❌
- Tradability: 0.618 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json