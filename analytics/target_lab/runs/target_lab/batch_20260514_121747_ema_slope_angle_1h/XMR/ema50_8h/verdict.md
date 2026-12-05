# Target Lab Report: XMR_ema50_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.977 | 1.5/2.5 | |
| default | Win Rate | 66.65% | 0.50/0.55 | |
| default | IC | 0.7752 | 0.02/0.04 | |
| default | Stability σ | 83.457 | 1.5/1.0 | |
| default | Tradability | 57.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.977 vs 1.5/2.5 → ✅
- Win Rate: 0.666 vs 0.5/0.55 → ✅
- IC: 0.775 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 83.457 vs 1.5/1.0 → ❌
- Tradability: 0.575 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json