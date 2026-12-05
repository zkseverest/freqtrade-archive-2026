# Target Lab Report: DASH_sma100_8h

**Pair:** DASH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 26.795 | 1.5/2.5 | |
| default | Win Rate | 68.81% | 0.50/0.55 | |
| default | IC | 0.8280 | 0.02/0.04 | |
| default | Stability σ | 3.468 | 1.5/1.0 | |
| default | Tradability | 111.97% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 26.795 vs 1.5/2.5 → ✅
- Win Rate: 0.688 vs 0.5/0.55 → ✅
- IC: 0.828 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.468 vs 1.5/1.0 → ❌
- Tradability: 1.120 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json