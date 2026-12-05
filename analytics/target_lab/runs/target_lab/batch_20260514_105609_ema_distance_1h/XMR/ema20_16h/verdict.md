# Target Lab Report: XMR_ema20_16h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.486 | 1.5/2.5 | |
| default | Win Rate | 96.43% | 0.50/0.55 | |
| default | IC | 0.1374 | 0.02/0.04 | |
| default | Stability σ | 5.587 | 1.5/1.0 | |
| default | Tradability | 2236.82% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.486 vs 1.5/2.5 → ✅
- Win Rate: 0.964 vs 0.5/0.55 → ✅
- IC: 0.137 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.587 vs 1.5/1.0 → ❌
- Tradability: 22.368 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json