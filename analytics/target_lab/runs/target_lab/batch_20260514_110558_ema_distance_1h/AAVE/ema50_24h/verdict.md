# Target Lab Report: AAVE_ema50_24h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.781 | 1.5/2.5 | |
| default | Win Rate | 95.87% | 0.50/0.55 | |
| default | IC | 0.3012 | 0.02/0.04 | |
| default | Stability σ | 5.240 | 1.5/1.0 | |
| default | Tradability | 38.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.781 vs 1.5/2.5 → ✅
- Win Rate: 0.959 vs 0.5/0.55 → ✅
- IC: 0.301 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.240 vs 1.5/1.0 → ❌
- Tradability: 0.381 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json