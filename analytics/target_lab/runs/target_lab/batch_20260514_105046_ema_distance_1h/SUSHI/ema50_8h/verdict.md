# Target Lab Report: SUSHI_ema50_8h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 41.080 | 1.5/2.5 | |
| default | Win Rate | 80.48% | 0.50/0.55 | |
| default | IC | 0.6925 | 0.02/0.04 | |
| default | Stability σ | 13.935 | 1.5/1.0 | |
| default | Tradability | 67.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 41.080 vs 1.5/2.5 → ✅
- Win Rate: 0.805 vs 0.5/0.55 → ✅
- IC: 0.693 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.935 vs 1.5/1.0 → ❌
- Tradability: 0.672 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json