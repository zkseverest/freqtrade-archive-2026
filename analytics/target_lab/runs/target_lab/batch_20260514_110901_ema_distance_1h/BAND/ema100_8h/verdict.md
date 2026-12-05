# Target Lab Report: BAND_ema100_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 32.917 | 1.5/2.5 | |
| default | Win Rate | 72.03% | 0.50/0.55 | |
| default | IC | 0.8199 | 0.02/0.04 | |
| default | Stability σ | 37.539 | 1.5/1.0 | |
| default | Tradability | 101.40% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 32.917 vs 1.5/2.5 → ✅
- Win Rate: 0.720 vs 0.5/0.55 → ✅
- IC: 0.820 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 37.539 vs 1.5/1.0 → ❌
- Tradability: 1.014 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json