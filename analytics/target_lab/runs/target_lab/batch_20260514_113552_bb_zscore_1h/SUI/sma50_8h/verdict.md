# Target Lab Report: SUI_sma50_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.957 | 1.5/2.5 | |
| default | Win Rate | 78.93% | 0.50/0.55 | |
| default | IC | 0.6659 | 0.02/0.04 | |
| default | Stability σ | 8.100 | 1.5/1.0 | |
| default | Tradability | 79.24% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.957 vs 1.5/2.5 → ✅
- Win Rate: 0.789 vs 0.5/0.55 → ✅
- IC: 0.666 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.100 vs 1.5/1.0 → ❌
- Tradability: 0.792 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json