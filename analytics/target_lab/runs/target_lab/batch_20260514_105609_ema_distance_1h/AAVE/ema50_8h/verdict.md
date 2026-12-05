# Target Lab Report: AAVE_ema50_8h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.167 | 1.5/2.5 | |
| default | Win Rate | 81.68% | 0.50/0.55 | |
| default | IC | 0.6604 | 0.02/0.04 | |
| default | Stability σ | 3.466 | 1.5/1.0 | |
| default | Tradability | 4659.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.167 vs 1.5/2.5 → ✅
- Win Rate: 0.817 vs 0.5/0.55 → ✅
- IC: 0.660 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.466 vs 1.5/1.0 → ❌
- Tradability: 46.591 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json