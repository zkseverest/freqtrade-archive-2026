# Target Lab Report: BTC_sma100_16h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.082 | 1.5/2.5 | |
| default | Win Rate | 77.21% | 0.50/0.55 | |
| default | IC | 0.6231 | 0.02/0.04 | |
| default | Stability σ | 1.491 | 1.5/1.0 | |
| default | Tradability | 74.71% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.082 vs 1.5/2.5 → ✅
- Win Rate: 0.772 vs 0.5/0.55 → ✅
- IC: 0.623 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.491 vs 1.5/1.0 → ⚠️
- Tradability: 0.747 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json