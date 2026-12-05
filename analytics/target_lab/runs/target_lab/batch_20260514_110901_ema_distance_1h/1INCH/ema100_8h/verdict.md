# Target Lab Report: 1INCH_ema100_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.930 | 1.5/2.5 | |
| default | Win Rate | 70.99% | 0.50/0.55 | |
| default | IC | 0.8023 | 0.02/0.04 | |
| default | Stability σ | 13.306 | 1.5/1.0 | |
| default | Tradability | 95.58% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.930 vs 1.5/2.5 → ✅
- Win Rate: 0.710 vs 0.5/0.55 → ✅
- IC: 0.802 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.306 vs 1.5/1.0 → ❌
- Tradability: 0.956 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json