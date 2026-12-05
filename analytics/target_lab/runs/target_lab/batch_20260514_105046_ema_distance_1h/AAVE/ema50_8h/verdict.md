# Target Lab Report: AAVE_ema50_8h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.712 | 1.5/2.5 | |
| default | Win Rate | 81.15% | 0.50/0.55 | |
| default | IC | 0.6707 | 0.02/0.04 | |
| default | Stability σ | 9.665 | 1.5/1.0 | |
| default | Tradability | 67.02% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.712 vs 1.5/2.5 → ✅
- Win Rate: 0.811 vs 0.5/0.55 → ✅
- IC: 0.671 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.665 vs 1.5/1.0 → ❌
- Tradability: 0.670 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json