# Target Lab Report: 1INCH_ema20_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.593 | 1.5/2.5 | |
| default | Win Rate | 96.86% | 0.50/0.55 | |
| default | IC | 0.1612 | 0.02/0.04 | |
| default | Stability σ | 6.305 | 1.5/1.0 | |
| default | Tradability | 2144.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.593 vs 1.5/2.5 → ✅
- Win Rate: 0.969 vs 0.5/0.55 → ✅
- IC: 0.161 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.305 vs 1.5/1.0 → ❌
- Tradability: 21.445 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json