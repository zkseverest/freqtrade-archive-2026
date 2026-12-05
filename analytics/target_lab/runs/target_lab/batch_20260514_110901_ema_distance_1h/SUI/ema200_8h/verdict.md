# Target Lab Report: SUI_ema200_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 27.113 | 1.5/2.5 | |
| default | Win Rate | 66.44% | 0.50/0.55 | |
| default | IC | 0.8831 | 0.02/0.04 | |
| default | Stability σ | 8.364 | 1.5/1.0 | |
| default | Tradability | 134.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 27.113 vs 1.5/2.5 → ✅
- Win Rate: 0.664 vs 0.5/0.55 → ✅
- IC: 0.883 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.364 vs 1.5/1.0 → ❌
- Tradability: 1.347 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json