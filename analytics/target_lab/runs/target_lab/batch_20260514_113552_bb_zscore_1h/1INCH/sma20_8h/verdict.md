# Target Lab Report: 1INCH_sma20_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.962 | 1.5/2.5 | |
| default | Win Rate | 93.36% | 0.50/0.55 | |
| default | IC | 0.2988 | 0.02/0.04 | |
| default | Stability σ | 22.293 | 1.5/1.0 | |
| default | Tradability | 49.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.962 vs 1.5/2.5 → ✅
- Win Rate: 0.934 vs 0.5/0.55 → ✅
- IC: 0.299 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 22.293 vs 1.5/1.0 → ❌
- Tradability: 0.496 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json