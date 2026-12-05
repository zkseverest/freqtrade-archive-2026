# Target Lab Report: TON_ema50_16h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.042 | 1.5/2.5 | |
| default | Win Rate | 90.49% | 0.50/0.55 | |
| default | IC | 0.5041 | 0.02/0.04 | |
| default | Stability σ | 3.682 | 1.5/1.0 | |
| default | Tradability | 44.87% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.042 vs 1.5/2.5 → ✅
- Win Rate: 0.905 vs 0.5/0.55 → ✅
- IC: 0.504 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.682 vs 1.5/1.0 → ❌
- Tradability: 0.449 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json