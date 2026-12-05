# Target Lab Report: BCH_ema100_8h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.252 | 1.5/2.5 | |
| default | Win Rate | 72.96% | 0.50/0.55 | |
| default | IC | 0.7783 | 0.02/0.04 | |
| default | Stability σ | 11.877 | 1.5/1.0 | |
| default | Tradability | 84.23% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.252 vs 1.5/2.5 → ✅
- Win Rate: 0.730 vs 0.5/0.55 → ✅
- IC: 0.778 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.877 vs 1.5/1.0 → ❌
- Tradability: 0.842 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json