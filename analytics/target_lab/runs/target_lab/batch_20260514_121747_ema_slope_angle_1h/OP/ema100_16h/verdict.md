# Target Lab Report: OP_ema100_16h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.503 | 1.5/2.5 | |
| default | Win Rate | 65.87% | 0.50/0.55 | |
| default | IC | 0.7929 | 0.02/0.04 | |
| default | Stability σ | 4.203 | 1.5/1.0 | |
| default | Tradability | 61.78% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.503 vs 1.5/2.5 → ✅
- Win Rate: 0.659 vs 0.5/0.55 → ✅
- IC: 0.793 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.203 vs 1.5/1.0 → ❌
- Tradability: 0.618 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json