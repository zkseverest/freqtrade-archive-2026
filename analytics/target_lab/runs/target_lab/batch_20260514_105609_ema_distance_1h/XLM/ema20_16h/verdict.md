# Target Lab Report: XLM_ema20_16h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 58.940 | 1.5/2.5 | |
| default | Win Rate | 96.75% | 0.50/0.55 | |
| default | IC | 0.1669 | 0.02/0.04 | |
| default | Stability σ | 2.860 | 1.5/1.0 | |
| default | Tradability | 2231.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 58.940 vs 1.5/2.5 → ✅
- Win Rate: 0.968 vs 0.5/0.55 → ✅
- IC: 0.167 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.860 vs 1.5/1.0 → ❌
- Tradability: 22.318 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json