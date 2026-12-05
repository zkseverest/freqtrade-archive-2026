# Target Lab Report: LINK_sma50_16h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 69.591 | 1.5/2.5 | |
| default | Win Rate | 91.96% | 0.50/0.55 | |
| default | IC | 0.3804 | 0.02/0.04 | |
| default | Stability σ | 6.043 | 1.5/1.0 | |
| default | Tradability | 55.68% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 69.591 vs 1.5/2.5 → ✅
- Win Rate: 0.920 vs 0.5/0.55 → ✅
- IC: 0.380 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.043 vs 1.5/1.0 → ❌
- Tradability: 0.557 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json