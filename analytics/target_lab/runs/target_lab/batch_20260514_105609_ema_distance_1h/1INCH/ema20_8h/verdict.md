# Target Lab Report: 1INCH_ema20_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.004 | 1.5/2.5 | |
| default | Win Rate | 94.70% | 0.50/0.55 | |
| default | IC | 0.4147 | 0.02/0.04 | |
| default | Stability σ | 23.779 | 1.5/1.0 | |
| default | Tradability | 3105.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.004 vs 1.5/2.5 → ✅
- Win Rate: 0.947 vs 0.5/0.55 → ✅
- IC: 0.415 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.779 vs 1.5/1.0 → ❌
- Tradability: 31.054 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json