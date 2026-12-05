# Target Lab Report: XLM_ema100_16h_a70

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.285 | 1.5/2.5 | |
| default | Win Rate | 74.11% | 0.50/0.55 | |
| default | IC | 0.6754 | 0.02/0.04 | |
| default | Stability σ | 1.510 | 1.5/1.0 | |
| default | Tradability | 59.13% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.285 vs 1.5/2.5 → ✅
- Win Rate: 0.741 vs 0.5/0.55 → ✅
- IC: 0.675 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.510 vs 1.5/1.0 → ❌
- Tradability: 0.591 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json