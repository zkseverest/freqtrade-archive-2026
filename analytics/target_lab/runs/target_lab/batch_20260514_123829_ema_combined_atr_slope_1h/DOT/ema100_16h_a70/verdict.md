# Target Lab Report: DOT_ema100_16h_a70

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.033 | 1.5/2.5 | |
| default | Win Rate | 73.87% | 0.50/0.55 | |
| default | IC | 0.6804 | 0.02/0.04 | |
| default | Stability σ | 7.937 | 1.5/1.0 | |
| default | Tradability | 60.40% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.033 vs 1.5/2.5 → ✅
- Win Rate: 0.739 vs 0.5/0.55 → ✅
- IC: 0.680 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.937 vs 1.5/1.0 → ❌
- Tradability: 0.604 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json