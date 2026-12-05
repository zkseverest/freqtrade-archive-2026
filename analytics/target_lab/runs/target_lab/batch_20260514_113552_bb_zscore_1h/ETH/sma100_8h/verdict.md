# Target Lab Report: ETH_sma100_8h

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.105 | 1.5/2.5 | |
| default | Win Rate | 67.31% | 0.50/0.55 | |
| default | IC | 0.7978 | 0.02/0.04 | |
| default | Stability σ | 18.515 | 1.5/1.0 | |
| default | Tradability | 108.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.105 vs 1.5/2.5 → ✅
- Win Rate: 0.673 vs 0.5/0.55 → ✅
- IC: 0.798 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 18.515 vs 1.5/1.0 → ❌
- Tradability: 1.085 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json