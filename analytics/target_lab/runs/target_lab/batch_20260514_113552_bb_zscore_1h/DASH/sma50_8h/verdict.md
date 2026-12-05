# Target Lab Report: DASH_sma50_8h

**Pair:** DASH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.597 | 1.5/2.5 | |
| default | Win Rate | 78.29% | 0.50/0.55 | |
| default | IC | 0.6848 | 0.02/0.04 | |
| default | Stability σ | 4.923 | 1.5/1.0 | |
| default | Tradability | 77.72% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.597 vs 1.5/2.5 → ✅
- Win Rate: 0.783 vs 0.5/0.55 → ✅
- IC: 0.685 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.923 vs 1.5/1.0 → ❌
- Tradability: 0.777 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json