# Target Lab Report: EGLD_ema50_8h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.239 | 1.5/2.5 | |
| default | Win Rate | 81.53% | 0.50/0.55 | |
| default | IC | 0.6844 | 0.02/0.04 | |
| default | Stability σ | 22.951 | 1.5/1.0 | |
| default | Tradability | 5167.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.239 vs 1.5/2.5 → ✅
- Win Rate: 0.815 vs 0.5/0.55 → ✅
- IC: 0.684 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 22.951 vs 1.5/1.0 → ❌
- Tradability: 51.670 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json