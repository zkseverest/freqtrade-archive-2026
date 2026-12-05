# Target Lab Report: SUSHI_ema50_16h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.836 | 1.5/2.5 | |
| default | Win Rate | 90.44% | 0.50/0.55 | |
| default | IC | 0.4693 | 0.02/0.04 | |
| default | Stability σ | 6.340 | 1.5/1.0 | |
| default | Tradability | 46.79% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.836 vs 1.5/2.5 → ✅
- Win Rate: 0.904 vs 0.5/0.55 → ✅
- IC: 0.469 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.340 vs 1.5/1.0 → ❌
- Tradability: 0.468 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json