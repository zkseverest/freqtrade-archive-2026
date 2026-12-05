# Target Lab Report: XMR_sma20_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.613 | 1.5/2.5 | |
| default | Win Rate | 92.34% | 0.50/0.55 | |
| default | IC | 0.2230 | 0.02/0.04 | |
| default | Stability σ | 67.190 | 1.5/1.0 | |
| default | Tradability | 43.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.613 vs 1.5/2.5 → ✅
- Win Rate: 0.923 vs 0.5/0.55 → ✅
- IC: 0.223 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 67.190 vs 1.5/1.0 → ❌
- Tradability: 0.440 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json