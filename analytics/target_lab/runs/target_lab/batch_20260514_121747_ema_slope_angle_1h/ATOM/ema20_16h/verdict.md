# Target Lab Report: ATOM_ema20_16h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.139 | 1.5/2.5 | |
| default | Win Rate | 86.80% | 0.50/0.55 | |
| default | IC | 0.5291 | 0.02/0.04 | |
| default | Stability σ | 8.150 | 1.5/1.0 | |
| default | Tradability | 60.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.139 vs 1.5/2.5 → ✅
- Win Rate: 0.868 vs 0.5/0.55 → ✅
- IC: 0.529 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.150 vs 1.5/1.0 → ❌
- Tradability: 0.606 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json