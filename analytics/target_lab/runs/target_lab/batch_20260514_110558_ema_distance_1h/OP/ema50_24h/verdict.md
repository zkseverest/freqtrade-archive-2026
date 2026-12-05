# Target Lab Report: OP_ema50_24h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.336 | 1.5/2.5 | |
| default | Win Rate | 97.27% | 0.50/0.55 | |
| default | IC | 0.3084 | 0.02/0.04 | |
| default | Stability σ | 8.710 | 1.5/1.0 | |
| default | Tradability | 39.54% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.336 vs 1.5/2.5 → ✅
- Win Rate: 0.973 vs 0.5/0.55 → ✅
- IC: 0.308 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.710 vs 1.5/1.0 → ❌
- Tradability: 0.395 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json