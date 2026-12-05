# Target Lab Report: EGLD_ema100_8h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 18.934 | 1.5/2.5 | |
| default | Win Rate | 60.21% | 0.50/0.55 | |
| default | IC | 0.8510 | 0.02/0.04 | |
| default | Stability σ | 44.440 | 1.5/1.0 | |
| default | Tradability | 58.81% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 18.934 vs 1.5/2.5 → ✅
- Win Rate: 0.602 vs 0.5/0.55 → ✅
- IC: 0.851 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 44.440 vs 1.5/1.0 → ❌
- Tradability: 0.588 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json