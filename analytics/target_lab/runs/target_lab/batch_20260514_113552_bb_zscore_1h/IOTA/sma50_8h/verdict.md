# Target Lab Report: IOTA_sma50_8h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.313 | 1.5/2.5 | |
| default | Win Rate | 78.42% | 0.50/0.55 | |
| default | IC | 0.6704 | 0.02/0.04 | |
| default | Stability σ | 3.914 | 1.5/1.0 | |
| default | Tradability | 77.79% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.313 vs 1.5/2.5 → ✅
- Win Rate: 0.784 vs 0.5/0.55 → ✅
- IC: 0.670 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.914 vs 1.5/1.0 → ❌
- Tradability: 0.778 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json