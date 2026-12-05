# Target Lab Report: SUI_ema20_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.210 | 1.5/2.5 | |
| default | Win Rate | 79.26% | 0.50/0.55 | |
| default | IC | 0.6741 | 0.02/0.04 | |
| default | Stability σ | 11.921 | 1.5/1.0 | |
| default | Tradability | 58.74% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.210 vs 1.5/2.5 → ✅
- Win Rate: 0.793 vs 0.5/0.55 → ✅
- IC: 0.674 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.921 vs 1.5/1.0 → ❌
- Tradability: 0.587 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json