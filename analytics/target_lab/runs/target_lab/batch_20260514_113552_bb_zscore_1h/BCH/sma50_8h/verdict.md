# Target Lab Report: BCH_sma50_8h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.000 | 1.5/2.5 | |
| default | Win Rate | 78.69% | 0.50/0.55 | |
| default | IC | 0.6239 | 0.02/0.04 | |
| default | Stability σ | 10.567 | 1.5/1.0 | |
| default | Tradability | 73.78% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.000 vs 1.5/2.5 → ✅
- Win Rate: 0.787 vs 0.5/0.55 → ✅
- IC: 0.624 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.567 vs 1.5/1.0 → ❌
- Tradability: 0.738 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json