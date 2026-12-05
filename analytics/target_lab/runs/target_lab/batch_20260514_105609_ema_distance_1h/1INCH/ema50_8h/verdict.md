# Target Lab Report: 1INCH_ema50_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.614 | 1.5/2.5 | |
| default | Win Rate | 81.78% | 0.50/0.55 | |
| default | IC | 0.6782 | 0.02/0.04 | |
| default | Stability σ | 21.356 | 1.5/1.0 | |
| default | Tradability | 5057.90% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.614 vs 1.5/2.5 → ✅
- Win Rate: 0.818 vs 0.5/0.55 → ✅
- IC: 0.678 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 21.356 vs 1.5/1.0 → ❌
- Tradability: 50.579 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json