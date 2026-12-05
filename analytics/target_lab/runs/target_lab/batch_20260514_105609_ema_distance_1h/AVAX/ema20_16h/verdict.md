# Target Lab Report: AVAX_ema20_16h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.869 | 1.5/2.5 | |
| default | Win Rate | 97.18% | 0.50/0.55 | |
| default | IC | 0.2038 | 0.02/0.04 | |
| default | Stability σ | 4.638 | 1.5/1.0 | |
| default | Tradability | 2210.24% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.869 vs 1.5/2.5 → ✅
- Win Rate: 0.972 vs 0.5/0.55 → ✅
- IC: 0.204 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.638 vs 1.5/1.0 → ❌
- Tradability: 22.102 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json