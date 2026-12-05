# Target Lab Report: 1INCH_sma50_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.633 | 1.5/2.5 | |
| default | Win Rate | 78.14% | 0.50/0.55 | |
| default | IC | 0.6518 | 0.02/0.04 | |
| default | Stability σ | 17.194 | 1.5/1.0 | |
| default | Tradability | 76.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.633 vs 1.5/2.5 → ✅
- Win Rate: 0.781 vs 0.5/0.55 → ✅
- IC: 0.652 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 17.194 vs 1.5/1.0 → ❌
- Tradability: 0.767 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json