# Target Lab Report: TON_ema100_8h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.983 | 1.5/2.5 | |
| default | Win Rate | 71.22% | 0.50/0.55 | |
| default | IC | 0.8073 | 0.02/0.04 | |
| default | Stability σ | 19.957 | 1.5/1.0 | |
| default | Tradability | 92.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.983 vs 1.5/2.5 → ✅
- Win Rate: 0.712 vs 0.5/0.55 → ✅
- IC: 0.807 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.957 vs 1.5/1.0 → ❌
- Tradability: 0.923 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json