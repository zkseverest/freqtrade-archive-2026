# Target Lab Report: AAVE_ema20_8h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.240 | 1.5/2.5 | |
| default | Win Rate | 93.47% | 0.50/0.55 | |
| default | IC | 0.4018 | 0.02/0.04 | |
| default | Stability σ | 11.226 | 1.5/1.0 | |
| default | Tradability | 42.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.240 vs 1.5/2.5 → ✅
- Win Rate: 0.935 vs 0.5/0.55 → ✅
- IC: 0.402 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.226 vs 1.5/1.0 → ❌
- Tradability: 0.426 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json