# Target Lab Report: XLM_ema200_16h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.379 | 1.5/2.5 | |
| default | Win Rate | 74.00% | 0.50/0.55 | |
| default | IC | 0.7708 | 0.02/0.04 | |
| default | Stability σ | 1.035 | 1.5/1.0 | |
| default | Tradability | 92.91% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.379 vs 1.5/2.5 → ✅
- Win Rate: 0.740 vs 0.5/0.55 → ✅
- IC: 0.771 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.035 vs 1.5/1.0 → ⚠️
- Tradability: 0.929 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json