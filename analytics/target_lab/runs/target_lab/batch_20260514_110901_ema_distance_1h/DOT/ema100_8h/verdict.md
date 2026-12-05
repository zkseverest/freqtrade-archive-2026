# Target Lab Report: DOT_ema100_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.270 | 1.5/2.5 | |
| default | Win Rate | 71.14% | 0.50/0.55 | |
| default | IC | 0.8128 | 0.02/0.04 | |
| default | Stability σ | 32.495 | 1.5/1.0 | |
| default | Tradability | 100.34% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.270 vs 1.5/2.5 → ✅
- Win Rate: 0.711 vs 0.5/0.55 → ✅
- IC: 0.813 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.495 vs 1.5/1.0 → ❌
- Tradability: 1.003 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json