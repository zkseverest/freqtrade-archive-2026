# Target Lab Report: DOT_sma100_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.849 | 1.5/2.5 | |
| default | Win Rate | 68.54% | 0.50/0.55 | |
| default | IC | 0.8150 | 0.02/0.04 | |
| default | Stability σ | 25.781 | 1.5/1.0 | |
| default | Tradability | 116.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.849 vs 1.5/2.5 → ✅
- Win Rate: 0.685 vs 0.5/0.55 → ✅
- IC: 0.815 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 25.781 vs 1.5/1.0 → ❌
- Tradability: 1.163 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json