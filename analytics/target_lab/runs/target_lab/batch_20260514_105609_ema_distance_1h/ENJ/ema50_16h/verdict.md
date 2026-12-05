# Target Lab Report: ENJ_ema50_16h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.860 | 1.5/2.5 | |
| default | Win Rate | 92.80% | 0.50/0.55 | |
| default | IC | 0.4512 | 0.02/0.04 | |
| default | Stability σ | 6.677 | 1.5/1.0 | |
| default | Tradability | 3265.43% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.860 vs 1.5/2.5 → ✅
- Win Rate: 0.928 vs 0.5/0.55 → ✅
- IC: 0.451 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.677 vs 1.5/1.0 → ❌
- Tradability: 32.654 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json