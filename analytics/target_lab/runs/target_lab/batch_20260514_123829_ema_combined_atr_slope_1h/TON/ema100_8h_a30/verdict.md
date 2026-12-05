# Target Lab Report: TON_ema100_8h_a30

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 29.520 | 1.5/2.5 | |
| default | Win Rate | 65.30% | 0.50/0.55 | |
| default | IC | 0.8396 | 0.02/0.04 | |
| default | Stability σ | 20.532 | 1.5/1.0 | |
| default | Tradability | 57.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 29.520 vs 1.5/2.5 → ✅
- Win Rate: 0.653 vs 0.5/0.55 → ✅
- IC: 0.840 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 20.532 vs 1.5/1.0 → ❌
- Tradability: 0.570 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json