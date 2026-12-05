# Target Lab Report: XLM_ema200_8h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 25.140 | 1.5/2.5 | |
| default | Win Rate | 64.49% | 0.50/0.55 | |
| default | IC | 0.8767 | 0.02/0.04 | |
| default | Stability σ | 89.600 | 1.5/1.0 | |
| default | Tradability | 138.50% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 25.140 vs 1.5/2.5 → ✅
- Win Rate: 0.645 vs 0.5/0.55 → ✅
- IC: 0.877 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 89.600 vs 1.5/1.0 → ❌
- Tradability: 1.385 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json