# Target Lab Report: XLM_ema50_8h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 27.683 | 1.5/2.5 | |
| default | Win Rate | 66.11% | 0.50/0.55 | |
| default | IC | 0.8028 | 0.02/0.04 | |
| default | Stability σ | 42.509 | 1.5/1.0 | |
| default | Tradability | 58.82% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 27.683 vs 1.5/2.5 → ✅
- Win Rate: 0.661 vs 0.5/0.55 → ✅
- IC: 0.803 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 42.509 vs 1.5/1.0 → ❌
- Tradability: 0.588 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json