# Target Lab Report: XMR_ema100_16h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.028 | 1.5/2.5 | |
| default | Win Rate | 84.06% | 0.50/0.55 | |
| default | IC | 0.6318 | 0.02/0.04 | |
| default | Stability σ | 3.555 | 1.5/1.0 | |
| default | Tradability | 55.70% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.028 vs 1.5/2.5 → ✅
- Win Rate: 0.841 vs 0.5/0.55 → ✅
- IC: 0.632 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.555 vs 1.5/1.0 → ❌
- Tradability: 0.557 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json