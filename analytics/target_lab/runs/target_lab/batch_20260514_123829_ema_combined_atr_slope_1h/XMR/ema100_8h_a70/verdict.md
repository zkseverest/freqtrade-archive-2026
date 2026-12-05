# Target Lab Report: XMR_ema100_8h_a70

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.180 | 1.5/2.5 | |
| default | Win Rate | 68.91% | 0.50/0.55 | |
| default | IC | 0.7817 | 0.02/0.04 | |
| default | Stability σ | 79.606 | 1.5/1.0 | |
| default | Tradability | 57.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.180 vs 1.5/2.5 → ✅
- Win Rate: 0.689 vs 0.5/0.55 → ✅
- IC: 0.782 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 79.606 vs 1.5/1.0 → ❌
- Tradability: 0.575 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json