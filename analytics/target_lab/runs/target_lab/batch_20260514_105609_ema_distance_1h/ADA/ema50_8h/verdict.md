# Target Lab Report: ADA_ema50_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.592 | 1.5/2.5 | |
| default | Win Rate | 82.50% | 0.50/0.55 | |
| default | IC | 0.6739 | 0.02/0.04 | |
| default | Stability σ | 9.898 | 1.5/1.0 | |
| default | Tradability | 5097.58% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.592 vs 1.5/2.5 → ✅
- Win Rate: 0.825 vs 0.5/0.55 → ✅
- IC: 0.674 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.898 vs 1.5/1.0 → ❌
- Tradability: 50.976 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json