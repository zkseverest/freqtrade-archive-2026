# Target Lab Report: SUI_ema100_8h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.725 | 1.5/2.5 | |
| default | Win Rate | 72.71% | 0.50/0.55 | |
| default | IC | 0.8087 | 0.02/0.04 | |
| default | Stability σ | 9.907 | 1.5/1.0 | |
| default | Tradability | 97.86% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.725 vs 1.5/2.5 → ✅
- Win Rate: 0.727 vs 0.5/0.55 → ✅
- IC: 0.809 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.907 vs 1.5/1.0 → ❌
- Tradability: 0.979 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json