# Target Lab Report: DASH_ema20_8h

**Pair:** DASH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.592 | 1.5/2.5 | |
| default | Win Rate | 94.02% | 0.50/0.55 | |
| default | IC | 0.4698 | 0.02/0.04 | |
| default | Stability σ | 7.137 | 1.5/1.0 | |
| default | Tradability | 2727.99% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.592 vs 1.5/2.5 → ✅
- Win Rate: 0.940 vs 0.5/0.55 → ✅
- IC: 0.470 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.137 vs 1.5/1.0 → ❌
- Tradability: 27.280 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json