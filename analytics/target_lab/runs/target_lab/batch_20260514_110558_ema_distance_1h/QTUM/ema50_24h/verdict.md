# Target Lab Report: QTUM_ema50_24h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.754 | 1.5/2.5 | |
| default | Win Rate | 96.71% | 0.50/0.55 | |
| default | IC | 0.2665 | 0.02/0.04 | |
| default | Stability σ | 7.019 | 1.5/1.0 | |
| default | Tradability | 37.87% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.754 vs 1.5/2.5 → ✅
- Win Rate: 0.967 vs 0.5/0.55 → ✅
- IC: 0.267 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.019 vs 1.5/1.0 → ❌
- Tradability: 0.379 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json