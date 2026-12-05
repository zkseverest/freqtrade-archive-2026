# Target Lab Report: ATOM_ema50_24h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.192 | 1.5/2.5 | |
| default | Win Rate | 96.03% | 0.50/0.55 | |
| default | IC | 0.2771 | 0.02/0.04 | |
| default | Stability σ | 9.365 | 1.5/1.0 | |
| default | Tradability | 39.51% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.192 vs 1.5/2.5 → ✅
- Win Rate: 0.960 vs 0.5/0.55 → ✅
- IC: 0.277 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.365 vs 1.5/1.0 → ❌
- Tradability: 0.395 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json