# Target Lab Report: BCH_ema20_8h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 42.342 | 1.5/2.5 | |
| default | Win Rate | 78.06% | 0.50/0.55 | |
| default | IC | 0.6458 | 0.02/0.04 | |
| default | Stability σ | 4.193 | 1.5/1.0 | |
| default | Tradability | 57.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 42.342 vs 1.5/2.5 → ✅
- Win Rate: 0.781 vs 0.5/0.55 → ✅
- IC: 0.646 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.193 vs 1.5/1.0 → ❌
- Tradability: 0.576 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json