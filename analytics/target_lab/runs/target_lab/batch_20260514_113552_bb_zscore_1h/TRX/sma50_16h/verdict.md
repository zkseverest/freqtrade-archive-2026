# Target Lab Report: TRX_sma50_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.379 | 1.5/2.5 | |
| default | Win Rate | 90.32% | 0.50/0.55 | |
| default | IC | 0.3986 | 0.02/0.04 | |
| default | Stability σ | 2.520 | 1.5/1.0 | |
| default | Tradability | 54.95% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.379 vs 1.5/2.5 → ✅
- Win Rate: 0.903 vs 0.5/0.55 → ✅
- IC: 0.399 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.520 vs 1.5/1.0 → ❌
- Tradability: 0.549 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json