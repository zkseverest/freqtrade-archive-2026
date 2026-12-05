# Target Lab Report: IOTA_ema20_8h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.287 | 1.5/2.5 | |
| default | Win Rate | 93.49% | 0.50/0.55 | |
| default | IC | 0.4305 | 0.02/0.04 | |
| default | Stability σ | 21.104 | 1.5/1.0 | |
| default | Tradability | 41.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.287 vs 1.5/2.5 → ✅
- Win Rate: 0.935 vs 0.5/0.55 → ✅
- IC: 0.431 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 21.104 vs 1.5/1.0 → ❌
- Tradability: 0.414 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json