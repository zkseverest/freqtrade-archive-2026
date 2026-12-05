# Target Lab Report: QTUM_ema20_8h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 52.556 | 1.5/2.5 | |
| default | Win Rate | 95.12% | 0.50/0.55 | |
| default | IC | 0.4219 | 0.02/0.04 | |
| default | Stability σ | 6.906 | 1.5/1.0 | |
| default | Tradability | 3263.69% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 52.556 vs 1.5/2.5 → ✅
- Win Rate: 0.951 vs 0.5/0.55 → ✅
- IC: 0.422 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.906 vs 1.5/1.0 → ❌
- Tradability: 32.637 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json