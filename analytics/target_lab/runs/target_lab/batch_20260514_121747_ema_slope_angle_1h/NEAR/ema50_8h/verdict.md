# Target Lab Report: NEAR_ema50_8h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.236 | 1.5/2.5 | |
| default | Win Rate | 68.11% | 0.50/0.55 | |
| default | IC | 0.8188 | 0.02/0.04 | |
| default | Stability σ | 27.604 | 1.5/1.0 | |
| default | Tradability | 60.11% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.236 vs 1.5/2.5 → ✅
- Win Rate: 0.681 vs 0.5/0.55 → ✅
- IC: 0.819 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.604 vs 1.5/1.0 → ❌
- Tradability: 0.601 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json