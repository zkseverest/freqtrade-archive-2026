# Target Lab Report: XMR_ema50_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.380 | 1.5/2.5 | |
| default | Win Rate | 84.68% | 0.50/0.55 | |
| default | IC | 0.6207 | 0.02/0.04 | |
| default | Stability σ | 75.795 | 1.5/1.0 | |
| default | Tradability | 4800.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.380 vs 1.5/2.5 → ✅
- Win Rate: 0.847 vs 0.5/0.55 → ✅
- IC: 0.621 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 75.795 vs 1.5/1.0 → ❌
- Tradability: 48.008 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json