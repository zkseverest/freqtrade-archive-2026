# Target Lab Report: TON_ema50_8h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 40.359 | 1.5/2.5 | |
| default | Win Rate | 81.78% | 0.50/0.55 | |
| default | IC | 0.6722 | 0.02/0.04 | |
| default | Stability σ | 16.246 | 1.5/1.0 | |
| default | Tradability | 6000.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 40.359 vs 1.5/2.5 → ✅
- Win Rate: 0.818 vs 0.5/0.55 → ✅
- IC: 0.672 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 16.246 vs 1.5/1.0 → ❌
- Tradability: 60.007 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json