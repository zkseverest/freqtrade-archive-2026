# Target Lab Report: AVAX_ema20_16h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.498 | 1.5/2.5 | |
| default | Win Rate | 86.80% | 0.50/0.55 | |
| default | IC | 0.5473 | 0.02/0.04 | |
| default | Stability σ | 4.296 | 1.5/1.0 | |
| default | Tradability | 61.50% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.498 vs 1.5/2.5 → ✅
- Win Rate: 0.868 vs 0.5/0.55 → ✅
- IC: 0.547 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.296 vs 1.5/1.0 → ❌
- Tradability: 0.615 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json