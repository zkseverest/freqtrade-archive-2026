# Target Lab Report: IOTA_ema50_16h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 58.472 | 1.5/2.5 | |
| default | Win Rate | 92.25% | 0.50/0.55 | |
| default | IC | 0.4781 | 0.02/0.04 | |
| default | Stability σ | 4.188 | 1.5/1.0 | |
| default | Tradability | 46.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 58.472 vs 1.5/2.5 → ✅
- Win Rate: 0.923 vs 0.5/0.55 → ✅
- IC: 0.478 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.188 vs 1.5/1.0 → ❌
- Tradability: 0.463 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json