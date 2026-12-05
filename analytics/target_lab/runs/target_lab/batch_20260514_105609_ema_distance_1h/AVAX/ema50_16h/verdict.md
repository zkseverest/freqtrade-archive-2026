# Target Lab Report: AVAX_ema50_16h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.821 | 1.5/2.5 | |
| default | Win Rate | 92.64% | 0.50/0.55 | |
| default | IC | 0.5023 | 0.02/0.04 | |
| default | Stability σ | 4.489 | 1.5/1.0 | |
| default | Tradability | 3666.99% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.821 vs 1.5/2.5 → ✅
- Win Rate: 0.926 vs 0.5/0.55 → ✅
- IC: 0.502 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.489 vs 1.5/1.0 → ❌
- Tradability: 36.670 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json