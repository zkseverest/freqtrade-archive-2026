# Target Lab Report: 1INCH_ema50_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.806 | 1.5/2.5 | |
| default | Win Rate | 90.96% | 0.50/0.55 | |
| default | IC | 0.4855 | 0.02/0.04 | |
| default | Stability σ | 4.733 | 1.5/1.0 | |
| default | Tradability | 46.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.806 vs 1.5/2.5 → ✅
- Win Rate: 0.910 vs 0.5/0.55 → ✅
- IC: 0.486 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.733 vs 1.5/1.0 → ❌
- Tradability: 0.463 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json