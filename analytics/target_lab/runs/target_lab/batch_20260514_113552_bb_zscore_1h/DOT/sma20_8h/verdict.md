# Target Lab Report: DOT_sma20_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 67.462 | 1.5/2.5 | |
| default | Win Rate | 93.00% | 0.50/0.55 | |
| default | IC | 0.3230 | 0.02/0.04 | |
| default | Stability σ | 29.757 | 1.5/1.0 | |
| default | Tradability | 50.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 67.462 vs 1.5/2.5 → ✅
- Win Rate: 0.930 vs 0.5/0.55 → ✅
- IC: 0.323 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 29.757 vs 1.5/1.0 → ❌
- Tradability: 0.504 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json