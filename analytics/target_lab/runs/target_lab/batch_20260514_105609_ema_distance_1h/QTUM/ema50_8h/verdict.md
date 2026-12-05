# Target Lab Report: QTUM_ema50_8h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 42.658 | 1.5/2.5 | |
| default | Win Rate | 82.47% | 0.50/0.55 | |
| default | IC | 0.6723 | 0.02/0.04 | |
| default | Stability σ | 5.295 | 1.5/1.0 | |
| default | Tradability | 5229.64% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 42.658 vs 1.5/2.5 → ✅
- Win Rate: 0.825 vs 0.5/0.55 → ✅
- IC: 0.672 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.295 vs 1.5/1.0 → ❌
- Tradability: 52.296 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json