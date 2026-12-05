# Target Lab Report: IOTA_sma20_16h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 75.094 | 1.5/2.5 | |
| default | Win Rate | 96.30% | 0.50/0.55 | |
| default | IC | 0.0345 | 0.02/0.04 | |
| default | Stability σ | 4.793 | 1.5/1.0 | |
| default | Tradability | 34.76% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 75.094 vs 1.5/2.5 → ✅
- Win Rate: 0.963 vs 0.5/0.55 → ✅
- IC: 0.034 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 4.793 vs 1.5/1.0 → ❌
- Tradability: 0.348 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json