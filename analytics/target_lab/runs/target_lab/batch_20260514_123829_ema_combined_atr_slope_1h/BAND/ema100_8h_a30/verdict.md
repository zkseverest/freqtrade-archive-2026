# Target Lab Report: BAND_ema100_8h_a30

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.988 | 1.5/2.5 | |
| default | Win Rate | 65.77% | 0.50/0.55 | |
| default | IC | 0.8486 | 0.02/0.04 | |
| default | Stability σ | 53.478 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.988 vs 1.5/2.5 → ✅
- Win Rate: 0.658 vs 0.5/0.55 → ✅
- IC: 0.849 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 53.478 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json