# Target Lab Report: XLM_ema20_16h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 52.229 | 1.5/2.5 | |
| default | Win Rate | 86.95% | 0.50/0.55 | |
| default | IC | 0.5205 | 0.02/0.04 | |
| default | Stability σ | 1.097 | 1.5/1.0 | |
| default | Tradability | 59.13% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 52.229 vs 1.5/2.5 → ✅
- Win Rate: 0.869 vs 0.5/0.55 → ✅
- IC: 0.520 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.097 vs 1.5/1.0 → ⚠️
- Tradability: 0.591 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json