# Target Lab Report: XMR_ema20_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.052 | 1.5/2.5 | |
| default | Win Rate | 93.22% | 0.50/0.55 | |
| default | IC | 0.3209 | 0.02/0.04 | |
| default | Stability σ | 46.766 | 1.5/1.0 | |
| default | Tradability | 37.30% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.052 vs 1.5/2.5 → ✅
- Win Rate: 0.932 vs 0.5/0.55 → ✅
- IC: 0.321 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 46.766 vs 1.5/1.0 → ❌
- Tradability: 0.373 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json