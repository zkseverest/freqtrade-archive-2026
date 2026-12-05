# Target Lab Report: ETH_ema20_8h

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.668 | 1.5/2.5 | |
| default | Win Rate | 91.91% | 0.50/0.55 | |
| default | IC | 0.4172 | 0.02/0.04 | |
| default | Stability σ | 1.144 | 1.5/1.0 | |
| default | Tradability | 39.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.668 vs 1.5/2.5 → ✅
- Win Rate: 0.919 vs 0.5/0.55 → ✅
- IC: 0.417 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.144 vs 1.5/1.0 → ⚠️
- Tradability: 0.391 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json