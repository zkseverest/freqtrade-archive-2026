# Target Lab Report: AVAX_ema20_8h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.331 | 1.5/2.5 | |
| default | Win Rate | 94.68% | 0.50/0.55 | |
| default | IC | 0.4568 | 0.02/0.04 | |
| default | Stability σ | 11.024 | 1.5/1.0 | |
| default | Tradability | 3249.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.331 vs 1.5/2.5 → ✅
- Win Rate: 0.947 vs 0.5/0.55 → ✅
- IC: 0.457 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.024 vs 1.5/1.0 → ❌
- Tradability: 32.490 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json