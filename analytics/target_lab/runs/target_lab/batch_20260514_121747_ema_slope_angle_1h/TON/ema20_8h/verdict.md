# Target Lab Report: TON_ema20_8h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.442 | 1.5/2.5 | |
| default | Win Rate | 77.66% | 0.50/0.55 | |
| default | IC | 0.6397 | 0.02/0.04 | |
| default | Stability σ | 17.285 | 1.5/1.0 | |
| default | Tradability | 57.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.442 vs 1.5/2.5 → ✅
- Win Rate: 0.777 vs 0.5/0.55 → ✅
- IC: 0.640 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 17.285 vs 1.5/1.0 → ❌
- Tradability: 0.570 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json