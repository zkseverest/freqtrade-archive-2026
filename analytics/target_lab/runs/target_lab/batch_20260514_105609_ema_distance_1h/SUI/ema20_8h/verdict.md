# Target Lab Report: SUI_ema20_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.069 | 1.5/2.5 | |
| default | Win Rate | 95.12% | 0.50/0.55 | |
| default | IC | 0.4359 | 0.02/0.04 | |
| default | Stability σ | 19.708 | 1.5/1.0 | |
| default | Tradability | 2731.28% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.069 vs 1.5/2.5 → ✅
- Win Rate: 0.951 vs 0.5/0.55 → ✅
- IC: 0.436 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.708 vs 1.5/1.0 → ❌
- Tradability: 27.313 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json