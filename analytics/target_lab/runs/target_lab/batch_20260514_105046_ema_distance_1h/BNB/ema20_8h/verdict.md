# Target Lab Report: BNB_ema20_8h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.615 | 1.5/2.5 | |
| default | Win Rate | 93.31% | 0.50/0.55 | |
| default | IC | 0.4067 | 0.02/0.04 | |
| default | Stability σ | 5.200 | 1.5/1.0 | |
| default | Tradability | 40.27% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.615 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.407 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.200 vs 1.5/1.0 → ❌
- Tradability: 0.403 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json