# Target Lab Report: ATOM_ema20_8h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 41.701 | 1.5/2.5 | |
| default | Win Rate | 77.81% | 0.50/0.55 | |
| default | IC | 0.6763 | 0.02/0.04 | |
| default | Stability σ | 32.779 | 1.5/1.0 | |
| default | Tradability | 58.99% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 41.701 vs 1.5/2.5 → ✅
- Win Rate: 0.778 vs 0.5/0.55 → ✅
- IC: 0.676 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.779 vs 1.5/1.0 → ❌
- Tradability: 0.590 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json