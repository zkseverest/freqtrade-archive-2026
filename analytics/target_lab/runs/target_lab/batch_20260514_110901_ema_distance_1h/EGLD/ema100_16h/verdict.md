# Target Lab Report: EGLD_ema100_16h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.889 | 1.5/2.5 | |
| default | Win Rate | 81.58% | 0.50/0.55 | |
| default | IC | 0.6504 | 0.02/0.04 | |
| default | Stability σ | 6.859 | 1.5/1.0 | |
| default | Tradability | 68.24% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.889 vs 1.5/2.5 → ✅
- Win Rate: 0.816 vs 0.5/0.55 → ✅
- IC: 0.650 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.859 vs 1.5/1.0 → ❌
- Tradability: 0.682 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json