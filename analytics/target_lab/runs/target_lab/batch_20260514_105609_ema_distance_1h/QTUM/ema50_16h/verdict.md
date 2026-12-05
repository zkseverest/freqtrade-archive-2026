# Target Lab Report: QTUM_ema50_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.860 | 1.5/2.5 | |
| default | Win Rate | 92.86% | 0.50/0.55 | |
| default | IC | 0.4351 | 0.02/0.04 | |
| default | Stability σ | 6.578 | 1.5/1.0 | |
| default | Tradability | 3670.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.860 vs 1.5/2.5 → ✅
- Win Rate: 0.929 vs 0.5/0.55 → ✅
- IC: 0.435 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.578 vs 1.5/1.0 → ❌
- Tradability: 36.704 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json