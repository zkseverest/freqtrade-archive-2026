# Target Lab Report: LINK_ema20_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.927 | 1.5/2.5 | |
| default | Win Rate | 94.14% | 0.50/0.55 | |
| default | IC | 0.4203 | 0.02/0.04 | |
| default | Stability σ | 13.790 | 1.5/1.0 | |
| default | Tradability | 3140.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.927 vs 1.5/2.5 → ✅
- Win Rate: 0.941 vs 0.5/0.55 → ✅
- IC: 0.420 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.790 vs 1.5/1.0 → ❌
- Tradability: 31.402 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json