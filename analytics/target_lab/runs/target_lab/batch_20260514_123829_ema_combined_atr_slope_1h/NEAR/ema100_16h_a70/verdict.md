# Target Lab Report: NEAR_ema100_16h_a70

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.256 | 1.5/2.5 | |
| default | Win Rate | 74.49% | 0.50/0.55 | |
| default | IC | 0.6863 | 0.02/0.04 | |
| default | Stability σ | 6.391 | 1.5/1.0 | |
| default | Tradability | 61.54% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.256 vs 1.5/2.5 → ✅
- Win Rate: 0.745 vs 0.5/0.55 → ✅
- IC: 0.686 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.391 vs 1.5/1.0 → ❌
- Tradability: 0.615 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json