# Target Lab Report: NEAR_ema50_16h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.611 | 1.5/2.5 | |
| default | Win Rate | 92.90% | 0.50/0.55 | |
| default | IC | 0.4954 | 0.02/0.04 | |
| default | Stability σ | 6.389 | 1.5/1.0 | |
| default | Tradability | 3280.63% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.611 vs 1.5/2.5 → ✅
- Win Rate: 0.929 vs 0.5/0.55 → ✅
- IC: 0.495 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.389 vs 1.5/1.0 → ❌
- Tradability: 32.806 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json