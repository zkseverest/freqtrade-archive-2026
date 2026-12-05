# Target Lab Report: ZEC_ema20_8h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 52.598 | 1.5/2.5 | |
| default | Win Rate | 94.27% | 0.50/0.55 | |
| default | IC | 0.4439 | 0.02/0.04 | |
| default | Stability σ | 9.715 | 1.5/1.0 | |
| default | Tradability | 42.14% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 52.598 vs 1.5/2.5 → ✅
- Win Rate: 0.943 vs 0.5/0.55 → ✅
- IC: 0.444 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.715 vs 1.5/1.0 → ❌
- Tradability: 0.421 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json