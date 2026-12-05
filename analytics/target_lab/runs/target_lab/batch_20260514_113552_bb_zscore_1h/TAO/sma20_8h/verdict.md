# Target Lab Report: TAO_sma20_8h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 72.288 | 1.5/2.5 | |
| default | Win Rate | 93.80% | 0.50/0.55 | |
| default | IC | 0.3257 | 0.02/0.04 | |
| default | Stability σ | 74.158 | 1.5/1.0 | |
| default | Tradability | 49.88% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 72.288 vs 1.5/2.5 → ✅
- Win Rate: 0.938 vs 0.5/0.55 → ✅
- IC: 0.326 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 74.158 vs 1.5/1.0 → ❌
- Tradability: 0.499 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json