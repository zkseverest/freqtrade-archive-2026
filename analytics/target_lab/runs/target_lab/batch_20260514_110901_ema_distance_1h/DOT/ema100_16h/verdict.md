# Target Lab Report: DOT_ema100_16h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.316 | 1.5/2.5 | |
| default | Win Rate | 82.11% | 0.50/0.55 | |
| default | IC | 0.6582 | 0.02/0.04 | |
| default | Stability σ | 7.106 | 1.5/1.0 | |
| default | Tradability | 70.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.316 vs 1.5/2.5 → ✅
- Win Rate: 0.821 vs 0.5/0.55 → ✅
- IC: 0.658 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.106 vs 1.5/1.0 → ❌
- Tradability: 0.704 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json