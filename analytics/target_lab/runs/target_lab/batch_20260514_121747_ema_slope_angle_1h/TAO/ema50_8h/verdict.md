# Target Lab Report: TAO_ema50_8h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.737 | 1.5/2.5 | |
| default | Win Rate | 68.65% | 0.50/0.55 | |
| default | IC | 0.8180 | 0.02/0.04 | |
| default | Stability σ | 23.294 | 1.5/1.0 | |
| default | Tradability | 58.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.737 vs 1.5/2.5 → ✅
- Win Rate: 0.686 vs 0.5/0.55 → ✅
- IC: 0.818 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.294 vs 1.5/1.0 → ❌
- Tradability: 0.584 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json