# Target Lab Report: TRX_ema20_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 62.219 | 1.5/2.5 | |
| default | Win Rate | 96.73% | 0.50/0.55 | |
| default | IC | 0.1462 | 0.02/0.04 | |
| default | Stability σ | 3.009 | 1.5/1.0 | |
| default | Tradability | 5437.82% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 62.219 vs 1.5/2.5 → ✅
- Win Rate: 0.967 vs 0.5/0.55 → ✅
- IC: 0.146 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.009 vs 1.5/1.0 → ❌
- Tradability: 54.378 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json