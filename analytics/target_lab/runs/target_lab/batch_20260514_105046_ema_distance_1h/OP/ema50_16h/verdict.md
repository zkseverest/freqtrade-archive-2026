# Target Lab Report: OP_ema50_16h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 58.896 | 1.5/2.5 | |
| default | Win Rate | 91.22% | 0.50/0.55 | |
| default | IC | 0.4861 | 0.02/0.04 | |
| default | Stability σ | 7.032 | 1.5/1.0 | |
| default | Tradability | 48.23% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 58.896 vs 1.5/2.5 → ✅
- Win Rate: 0.912 vs 0.5/0.55 → ✅
- IC: 0.486 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.032 vs 1.5/1.0 → ❌
- Tradability: 0.482 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json