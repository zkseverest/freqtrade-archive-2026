# Target Lab Report: BAND_ema100_16h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.768 | 1.5/2.5 | |
| default | Win Rate | 82.55% | 0.50/0.55 | |
| default | IC | 0.6654 | 0.02/0.04 | |
| default | Stability σ | 6.331 | 1.5/1.0 | |
| default | Tradability | 70.20% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.768 vs 1.5/2.5 → ✅
- Win Rate: 0.825 vs 0.5/0.55 → ✅
- IC: 0.665 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.331 vs 1.5/1.0 → ❌
- Tradability: 0.702 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json