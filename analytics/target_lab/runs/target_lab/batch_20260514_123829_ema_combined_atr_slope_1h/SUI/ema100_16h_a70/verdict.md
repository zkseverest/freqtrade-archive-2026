# Target Lab Report: SUI_ema100_16h_a70

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.349 | 1.5/2.5 | |
| default | Win Rate | 73.14% | 0.50/0.55 | |
| default | IC | 0.6685 | 0.02/0.04 | |
| default | Stability σ | 5.630 | 1.5/1.0 | |
| default | Tradability | 60.71% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.349 vs 1.5/2.5 → ✅
- Win Rate: 0.731 vs 0.5/0.55 → ✅
- IC: 0.669 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.630 vs 1.5/1.0 → ❌
- Tradability: 0.607 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json