# Target Lab Report: 1INCH_ema50_24h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.000 | 1.5/2.5 | |
| default | Win Rate | 96.81% | 0.50/0.55 | |
| default | IC | 0.3112 | 0.02/0.04 | |
| default | Stability σ | 5.107 | 1.5/1.0 | |
| default | Tradability | 37.52% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.000 vs 1.5/2.5 → ✅
- Win Rate: 0.968 vs 0.5/0.55 → ✅
- IC: 0.311 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.107 vs 1.5/1.0 → ❌
- Tradability: 0.375 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json