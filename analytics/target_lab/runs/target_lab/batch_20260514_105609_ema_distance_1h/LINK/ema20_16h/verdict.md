# Target Lab Report: LINK_ema20_16h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.148 | 1.5/2.5 | |
| default | Win Rate | 96.89% | 0.50/0.55 | |
| default | IC | 0.1623 | 0.02/0.04 | |
| default | Stability σ | 4.898 | 1.5/1.0 | |
| default | Tradability | 2127.94% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.148 vs 1.5/2.5 → ✅
- Win Rate: 0.969 vs 0.5/0.55 → ✅
- IC: 0.162 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.898 vs 1.5/1.0 → ❌
- Tradability: 21.279 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json