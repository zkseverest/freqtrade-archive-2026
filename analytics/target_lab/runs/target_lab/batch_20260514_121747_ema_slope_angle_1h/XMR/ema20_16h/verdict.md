# Target Lab Report: XMR_ema20_16h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.570 | 1.5/2.5 | |
| default | Win Rate | 85.45% | 0.50/0.55 | |
| default | IC | 0.4711 | 0.02/0.04 | |
| default | Stability σ | 4.357 | 1.5/1.0 | |
| default | Tradability | 54.20% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.570 vs 1.5/2.5 → ✅
- Win Rate: 0.854 vs 0.5/0.55 → ✅
- IC: 0.471 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.357 vs 1.5/1.0 → ❌
- Tradability: 0.542 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json