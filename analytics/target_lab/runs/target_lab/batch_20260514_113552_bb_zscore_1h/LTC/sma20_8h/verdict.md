# Target Lab Report: LTC_sma20_8h

**Pair:** LTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.247 | 1.5/2.5 | |
| default | Win Rate | 93.28% | 0.50/0.55 | |
| default | IC | 0.2995 | 0.02/0.04 | |
| default | Stability σ | 53.918 | 1.5/1.0 | |
| default | Tradability | 49.15% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.247 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.300 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 53.918 vs 1.5/1.0 → ❌
- Tradability: 0.492 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json