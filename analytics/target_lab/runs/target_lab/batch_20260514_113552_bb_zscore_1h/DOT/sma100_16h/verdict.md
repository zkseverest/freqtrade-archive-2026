# Target Lab Report: DOT_sma100_16h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.519 | 1.5/2.5 | |
| default | Win Rate | 79.27% | 0.50/0.55 | |
| default | IC | 0.6456 | 0.02/0.04 | |
| default | Stability σ | 7.535 | 1.5/1.0 | |
| default | Tradability | 81.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.519 vs 1.5/2.5 → ✅
- Win Rate: 0.793 vs 0.5/0.55 → ✅
- IC: 0.646 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.535 vs 1.5/1.0 → ❌
- Tradability: 0.811 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json