# Target Lab Report: FIL_sma50_8h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.233 | 1.5/2.5 | |
| default | Win Rate | 78.29% | 0.50/0.55 | |
| default | IC | 0.6563 | 0.02/0.04 | |
| default | Stability σ | 23.019 | 1.5/1.0 | |
| default | Tradability | 78.39% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.233 vs 1.5/2.5 → ✅
- Win Rate: 0.783 vs 0.5/0.55 → ✅
- IC: 0.656 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.019 vs 1.5/1.0 → ❌
- Tradability: 0.784 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json