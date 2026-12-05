# Target Lab Report: LINK_sma20_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 71.797 | 1.5/2.5 | |
| default | Win Rate | 93.31% | 0.50/0.55 | |
| default | IC | 0.3031 | 0.02/0.04 | |
| default | Stability σ | 16.628 | 1.5/1.0 | |
| default | Tradability | 52.05% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 71.797 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.303 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 16.628 vs 1.5/1.0 → ❌
- Tradability: 0.521 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json