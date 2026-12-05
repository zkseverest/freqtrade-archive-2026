# Target Lab Report: SOL_ema20_8h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.024 | 1.5/2.5 | |
| default | Win Rate | 94.35% | 0.50/0.55 | |
| default | IC | 0.4315 | 0.02/0.04 | |
| default | Stability σ | 10.559 | 1.5/1.0 | |
| default | Tradability | 3494.39% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.024 vs 1.5/2.5 → ✅
- Win Rate: 0.944 vs 0.5/0.55 → ✅
- IC: 0.432 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.559 vs 1.5/1.0 → ❌
- Tradability: 34.944 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json