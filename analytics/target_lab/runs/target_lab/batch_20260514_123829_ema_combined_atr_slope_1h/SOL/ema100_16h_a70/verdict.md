# Target Lab Report: SOL_ema100_16h_a70

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.255 | 1.5/2.5 | |
| default | Win Rate | 76.44% | 0.50/0.55 | |
| default | IC | 0.6886 | 0.02/0.04 | |
| default | Stability σ | 5.769 | 1.5/1.0 | |
| default | Tradability | 60.72% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.255 vs 1.5/2.5 → ✅
- Win Rate: 0.764 vs 0.5/0.55 → ✅
- IC: 0.689 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.769 vs 1.5/1.0 → ❌
- Tradability: 0.607 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json