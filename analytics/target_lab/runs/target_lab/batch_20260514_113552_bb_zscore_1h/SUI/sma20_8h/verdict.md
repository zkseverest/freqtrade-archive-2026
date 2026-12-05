# Target Lab Report: SUI_sma20_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 68.849 | 1.5/2.5 | |
| default | Win Rate | 93.35% | 0.50/0.55 | |
| default | IC | 0.3334 | 0.02/0.04 | |
| default | Stability σ | 21.950 | 1.5/1.0 | |
| default | Tradability | 50.30% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 68.849 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.333 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 21.950 vs 1.5/1.0 → ❌
- Tradability: 0.503 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json