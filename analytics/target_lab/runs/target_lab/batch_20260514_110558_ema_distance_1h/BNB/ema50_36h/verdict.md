# Target Lab Report: BNB_ema50_36h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.837 | 1.5/2.5 | |
| default | Win Rate | 97.42% | 0.50/0.55 | |
| default | IC | 0.1845 | 0.02/0.04 | |
| default | Stability σ | 6.100 | 1.5/1.0 | |
| default | Tradability | 27.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.837 vs 1.5/2.5 → ✅
- Win Rate: 0.974 vs 0.5/0.55 → ✅
- IC: 0.185 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.100 vs 1.5/1.0 → ❌
- Tradability: 0.276 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json