# Target Lab Report: ATOM_ema50_36h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.470 | 1.5/2.5 | |
| default | Win Rate | 97.38% | 0.50/0.55 | |
| default | IC | 0.1235 | 0.02/0.04 | |
| default | Stability σ | 9.335 | 1.5/1.0 | |
| default | Tradability | 31.74% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.470 vs 1.5/2.5 → ✅
- Win Rate: 0.974 vs 0.5/0.55 → ✅
- IC: 0.124 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.335 vs 1.5/1.0 → ❌
- Tradability: 0.317 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json