# Target Lab Report: NEAR_sma20_8h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 73.169 | 1.5/2.5 | |
| default | Win Rate | 93.84% | 0.50/0.55 | |
| default | IC | 0.3213 | 0.02/0.04 | |
| default | Stability σ | 34.508 | 1.5/1.0 | |
| default | Tradability | 51.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 73.169 vs 1.5/2.5 → ✅
- Win Rate: 0.938 vs 0.5/0.55 → ✅
- IC: 0.321 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 34.508 vs 1.5/1.0 → ❌
- Tradability: 0.514 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json