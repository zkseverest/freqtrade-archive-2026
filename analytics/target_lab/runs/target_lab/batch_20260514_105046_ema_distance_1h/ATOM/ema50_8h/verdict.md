# Target Lab Report: ATOM_ema50_8h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 41.840 | 1.5/2.5 | |
| default | Win Rate | 81.66% | 0.50/0.55 | |
| default | IC | 0.6888 | 0.02/0.04 | |
| default | Stability σ | 27.853 | 1.5/1.0 | |
| default | Tradability | 68.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 41.840 vs 1.5/2.5 → ✅
- Win Rate: 0.817 vs 0.5/0.55 → ✅
- IC: 0.689 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.853 vs 1.5/1.0 → ❌
- Tradability: 0.684 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json