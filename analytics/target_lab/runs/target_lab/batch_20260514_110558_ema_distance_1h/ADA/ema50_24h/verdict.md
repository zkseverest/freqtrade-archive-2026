# Target Lab Report: ADA_ema50_24h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.677 | 1.5/2.5 | |
| default | Win Rate | 97.64% | 0.50/0.55 | |
| default | IC | 0.3263 | 0.02/0.04 | |
| default | Stability σ | 9.140 | 1.5/1.0 | |
| default | Tradability | 38.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.677 vs 1.5/2.5 → ✅
- Win Rate: 0.976 vs 0.5/0.55 → ✅
- IC: 0.326 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.140 vs 1.5/1.0 → ❌
- Tradability: 0.382 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json