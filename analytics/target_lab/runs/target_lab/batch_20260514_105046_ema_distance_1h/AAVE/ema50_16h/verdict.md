# Target Lab Report: AAVE_ema50_16h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.053 | 1.5/2.5 | |
| default | Win Rate | 91.57% | 0.50/0.55 | |
| default | IC | 0.4546 | 0.02/0.04 | |
| default | Stability σ | 1.592 | 1.5/1.0 | |
| default | Tradability | 46.60% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.053 vs 1.5/2.5 → ✅
- Win Rate: 0.916 vs 0.5/0.55 → ✅
- IC: 0.455 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.592 vs 1.5/1.0 → ❌
- Tradability: 0.466 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json